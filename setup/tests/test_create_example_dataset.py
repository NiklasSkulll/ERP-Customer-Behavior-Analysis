"""Exercise the CSV transformation using entirely invented records."""

import csv
from decimal import Decimal
from pathlib import Path
import subprocess
import sys
import tempfile
import unittest
from unittest.mock import patch
import importlib.util


SCRIPT = Path(__file__).resolve().parents[1] / "create_example_dataset.py"
ORDERS = "001_order_header_pos_data.csv"
CUSTOMERS = "002_customer_master_data.csv"
REASONS = "003_order_sddocumentreason_mapping.csv"
INDUSTRIES = "004_customer_industry_mapping.csv"
ORDER_COLUMNS = (
    "SALESORDER SALESORDERTYPE OVERALLSDPROCESSSTATUS SDDOCUMENTREASON "
    "OVERALLSDDOCUMENTREJECTIONSTS SALESORDERDATE SOLDTOPARTY TOTALNETAMOUNT "
    "TRANSACTIONCURRENCY SALESORDERITEM"
).split()


class DatasetTests(unittest.TestCase):
    def setUp(self):
        self.temp = tempfile.TemporaryDirectory()
        self.addCleanup(self.temp.cleanup)
        self.root = Path(self.temp.name)
        self.source = self.root / "source"
        self.source.mkdir()
        self.output = self.root / "output"
        self.write(ORDERS, ORDER_COLUMNS, [
            ["0001", "OR", "A", "01", "A", "2025-01-01", "001", "120.50", "EUR", "10"],
            ["0001", "OR", "A", "01", "A", "2025-01-01", "001", "120.50", "EUR", "20"],
            ["0002", "OR", "B", "02", "B", "2025-02-01", "001", "120.500", "GBP", "10"],
            ["0003", "OR", "C", "99", "C", "2025-03-01", "999", "-12.50", "EUR", "10"],
            ["0004", "OR", "A", "", "A", "2025-04-01", "002", "0", "EUR", "10"],
            ["0005", "OR", "A", "01", "A", "2025-05-01", "002", "", "EUR", "10"],
        ])
        self.write(CUSTOMERS, ["CUSTOMER", "INDUSTRY"],
                   [["001", "I1"], ["002", "I2"], ["003", ""]])
        self.write(REASONS, ["SDDOCUMENTREASON", "SDDOCUMENTREASON_TEXT"],
                   [["01", "Regulär"], ["02", "Sonderfall"], ["03", "Unused"]])
        self.write(INDUSTRIES, ["INDUSTRY", "INDUSTRY_TEXT"],
                   [["I1", "Trade"], ["I2", "Services"], ["I3", "Unused"]])

    def write(self, name, columns, rows, delimiter=";"):
        with (self.source / name).open("w", encoding="utf-8", newline="") as stream:
            writer = csv.writer(stream, delimiter=delimiter)
            writer.writerow(columns)
            writer.writerows(rows)

    def read(self, folder, name, delimiter=";"):
        with (folder / name).open(encoding="utf-8-sig", newline="") as stream:
            return list(csv.DictReader(stream, delimiter=delimiter))

    def run_script(self, *extra):
        return subprocess.run(
            [sys.executable, "-B", str(SCRIPT), "--input-dir", str(self.source),
             "--output-dir", str(self.output), *extra],
            capture_output=True, text=True,
        )

    def test_preserves_orders_referenced_relationships_and_source_bytes(self):
        before = {p.name: p.read_bytes() for p in self.source.iterdir()}
        result = self.run_script("--min-amount", "20", "--max-amount", "30")
        self.assertEqual(result.returncode, 0, result.stderr)
        self.assertTrue(self.output.is_dir(), "Expected the transformed dataset directory")
        self.assertEqual({p.name for p in self.output.iterdir()}, set(before))
        self.assertEqual(before, {p.name: p.read_bytes() for p in self.source.iterdir()})
        orders = self.read(self.output, ORDERS)
        original = self.read(self.source, ORDERS)
        self.assertEqual(len(orders), 6)
        changed = {"SALESORDER", "SDDOCUMENTREASON", "SOLDTOPARTY", "TOTALNETAMOUNT"}
        for old, new in zip(original, orders):
            for field in set(ORDER_COLUMNS) - changed:
                self.assertEqual(old[field], new[field])
        self.assertEqual(orders[0]["SALESORDER"], orders[1]["SALESORDER"])
        self.assertEqual(len({r["SALESORDER"] for r in orders}), 5)
        self.assertTrue({r["SALESORDER"] for r in orders}.isdisjoint(
            {r["SALESORDER"] for r in original}))
        customers = self.read(self.output, CUSTOMERS)
        self.assertEqual(orders[0]["SOLDTOPARTY"], customers[0]["CUSTOMER"])
        self.assertEqual(orders[2]["SOLDTOPARTY"], customers[0]["CUSTOMER"])
        self.assertEqual(orders[4]["SOLDTOPARTY"], customers[1]["CUSTOMER"])
        self.assertNotIn(orders[3]["SOLDTOPARTY"], {r["CUSTOMER"] for r in customers})
        self.assertEqual(len(customers), 2)
        reasons = self.read(self.output, REASONS)
        self.assertEqual(orders[0]["SDDOCUMENTREASON"], reasons[0]["SDDOCUMENTREASON"])
        self.assertEqual(orders[2]["SDDOCUMENTREASON"], reasons[1]["SDDOCUMENTREASON"])
        self.assertEqual(reasons[0]["SDDOCUMENTREASON_TEXT"], "Regulär")
        self.assertEqual(len(reasons), 2)
        self.assertNotIn(orders[3]["SDDOCUMENTREASON"],
                         {r["SDDOCUMENTREASON"] for r in reasons})
        self.assertEqual(orders[4]["SDDOCUMENTREASON"], "")
        industries = self.read(self.output, INDUSTRIES)
        self.assertEqual(customers[0]["INDUSTRY"], industries[0]["INDUSTRY"])
        self.assertEqual(customers[1]["INDUSTRY"], industries[1]["INDUSTRY"])
        self.assertEqual(len(industries), 2)
        for rows, column, prefix in (
            (orders, "SALESORDER", "SO"), (orders, "SOLDTOPARTY", "CU"),
            (customers, "CUSTOMER", "CU"), (orders, "SDDOCUMENTREASON", "R"),
            (reasons, "SDDOCUMENTREASON", "R"), (customers, "INDUSTRY", "I"),
            (industries, "INDUSTRY", "I"),
        ):
            for row in rows:
                if row[column]:
                    self.assertRegex(row[column], rf"^{prefix}[0-9]{{12}}$")
        amounts = [r["TOTALNETAMOUNT"] for r in orders]
        self.assertEqual(amounts[0], amounts[1])
        self.assertEqual(amounts[0], amounts[2])
        self.assertTrue(Decimal("20") <= Decimal(amounts[0]) <= Decimal("30"))
        self.assertTrue(Decimal("-30") <= Decimal(amounts[3]) <= Decimal("-20"))
        self.assertEqual(amounts[4:], ["0.00", ""])
        self.assertNotEqual(Decimal(amounts[0]), Decimal("120.50"))

    def test_refuses_existing_output_without_modifying_it(self):
        self.output.mkdir()
        sentinel = self.output / ORDERS
        sentinel.write_text("keep", encoding="utf-8")
        self.assertNotEqual(self.run_script().returncode, 0)
        self.assertEqual(sentinel.read_text(), "keep")
        self.assertEqual(list(self.output.iterdir()), [sentinel])

    def split_customers(self, parts=9):
        for number in range(1, parts + 1):
            rows = [["001", "I1"]] if number == 1 else [["003", ""]]
            if number == parts:
                rows = [["002", "I2"]]
            self.write(f"002_customer_master_data_{number:02d}.csv",
                       ["CUSTOMER", "INDUSTRY"], rows)

    def test_combines_nine_parts_and_filters_before_mapping(self):
        self.split_customers()
        # A stale unnumbered extract must not be included or even parsed.
        (self.source / CUSTOMERS).write_text("invalid unselected file", encoding="utf-8")
        before = {p.name: p.read_bytes() for p in self.source.iterdir()}
        result = self.run_script("--customer-master-parts", "9")
        self.assertEqual(result.returncode, 0, result.stderr)
        self.assertEqual({p.name for p in self.output.iterdir()},
                         {ORDERS, CUSTOMERS, REASONS, INDUSTRIES})
        self.assertEqual(before, {p.name: p.read_bytes() for p in self.source.iterdir()})
        customers = self.read(self.output, CUSTOMERS)
        orders = self.read(self.output, ORDERS)
        self.assertEqual(len(customers), 2)
        self.assertEqual(customers[0]["CUSTOMER"], orders[0]["SOLDTOPARTY"])
        self.assertEqual(customers[1]["CUSTOMER"], orders[4]["SOLDTOPARTY"])
        self.assertNotIn(orders[3]["SOLDTOPARTY"], {r["CUSTOMER"] for r in customers})
        self.assertEqual(len(orders), 6)
        self.assertIn(f"Created {CUSTOMERS}: 2 rows", result.stdout)

    def test_parts_preserve_identical_referenced_duplicates(self):
        self.split_customers(3)
        (self.source / CUSTOMERS).unlink()
        self.write("002_customer_master_data_02.csv", ["CUSTOMER", "INDUSTRY"],
                   [["003", ""], ["001", "I1"]])
        result = self.run_script("--customer-master-parts", "3")
        self.assertEqual(result.returncode, 0, result.stderr)
        customers = self.read(self.output, CUSTOMERS)
        self.assertEqual(len(customers), 3)
        self.assertEqual(customers[0], customers[1])

    def test_single_file_filter_preserves_missing_industry_and_distinct_string_ids(self):
        self.write(CUSTOMERS, ["CUSTOMER", "INDUSTRY"],
                   [["001", ""], ["1", "I1"], ["002", "I2"], ["", "I3"]])
        result = self.run_script()
        self.assertEqual(result.returncode, 0, result.stderr)
        customers = self.read(self.output, CUSTOMERS)
        self.assertEqual(len(customers), 2)
        self.assertEqual(customers[0]["INDUSTRY"], "")
        # I1 is used only by the excluded customer "1", and I3 only by an
        # empty-key row. Neither must pull an industry into the output.
        industries = self.read(self.output, INDUSTRIES)
        self.assertEqual(len(industries), 1)
        self.assertEqual(industries[0]["INDUSTRY_TEXT"], "Services")

    def test_filter_with_no_ordering_customers_writes_header_only(self):
        rows = self.read(self.source, ORDERS)
        for row in rows:
            row["SOLDTOPARTY"] = ""
        self.write(ORDERS, ORDER_COLUMNS, [[r[c] for c in ORDER_COLUMNS] for r in rows])
        self.write(CUSTOMERS, ["CUSTOMER", "INDUSTRY"], [["", "I1"], ["001", "I1"]])
        result = self.run_script()
        self.assertEqual(result.returncode, 0, result.stderr)
        self.assertEqual(self.read(self.output, CUSTOMERS), [])
        self.assertEqual(self.read(self.output, INDUSTRIES), [])
        self.assertEqual(len(self.read(self.output, ORDERS)), 6)

    def test_missing_part_does_not_fall_back_to_unnumbered_file(self):
        self.split_customers(2)
        result = self.run_script("--customer-master-parts", "3")
        self.assertNotEqual(result.returncode, 0)
        self.assertIn("002_customer_master_data_03.csv", result.stderr)
        self.assertFalse(self.output.exists())

    def test_rejects_nonpositive_and_noninteger_part_counts(self):
        for value in ("0", "-1", "1.5", "nine"):
            with self.subTest(value=value):
                result = self.run_script("--customer-master-parts", value)
                self.assertNotEqual(result.returncode, 0)
                self.assertNotIn("Traceback", result.stderr)
                self.assertFalse(self.output.exists())

    def test_explicit_one_part_uses_numbered_filename(self):
        self.split_customers(1)
        (self.source / CUSTOMERS).unlink()
        result = self.run_script("--customer-master-parts", "1")
        self.assertEqual(result.returncode, 0, result.stderr)
        self.assertEqual(len(self.read(self.output, CUSTOMERS)), 1)

    def test_rejects_symlink_customer_part(self):
        self.split_customers(2)
        path = self.source / "002_customer_master_data_02.csv"
        outside = self.root / "other.csv"
        path.replace(outside)
        path.symlink_to(outside)
        result = self.run_script("--customer-master-parts", "2")
        self.assertNotEqual(result.returncode, 0)
        self.assertIn("Missing regular input file", result.stderr)
        self.assertFalse(self.output.exists())

    def test_rejects_conflicting_retained_customer_industries_across_parts(self):
        self.split_customers(2)
        self.write("002_customer_master_data_02.csv", ["CUSTOMER", "INDUSTRY"],
                   [["001", "I2"]])
        result = self.run_script("--customer-master-parts", "2")
        self.assertNotEqual(result.returncode, 0)
        self.assertIn("conflicting industry", result.stderr)
        self.assertFalse(self.output.exists())

    def test_filtered_rows_are_still_validated(self):
        self.split_customers(2)
        path = self.source / "002_customer_master_data_02.csv"
        with path.open("a", encoding="utf-8") as stream:
            stream.write("NOT_ORDERED;I1;EXTRA_TEST_VALUE\n")
        result = self.run_script("--customer-master-parts", "2")
        self.assertNotEqual(result.returncode, 0)
        self.assertIn("Malformed CSV row", result.stderr)
        self.assertNotIn("EXTRA_TEST_VALUE", result.stderr)
        self.assertFalse(self.output.exists())

    def test_changes_to_excluded_rows_prevent_publication(self):
        self.split_customers(3)
        spec = importlib.util.spec_from_file_location("example_dataset", SCRIPT)
        module = importlib.util.module_from_spec(spec)
        spec.loader.exec_module(module)
        collect = module.collect_values

        def change_after_collection(*args):
            result = collect(*args)
            path = self.source / "002_customer_master_data_02.csv"
            path.write_bytes(path.read_bytes().replace(b"003;", b"004;"))
            return result

        with patch.object(module, "collect_values", side_effect=change_after_collection):
            with self.assertRaisesRegex(ValueError, "changed"):
                module.transform(self.source, self.output, ";", ".", 100, 10_000_000,
                                 customer_master_parts=3)
        self.assertFalse(self.output.exists())
        self.assertEqual(list(self.root.glob(".example-dataset-*")), [])

    def test_preserves_orders_with_empty_fields_and_referenced_blank_descriptions(self):
        self.write(ORDERS, ORDER_COLUMNS, [
            ["0001", "OR", "A", "", "A", "2025-01-01", "", "", "EUR", "10"],
            ["0002", "OR", "A", "01", "A", "2025-02-01", "001", "12.50", "EUR", "10"],
            ["0003", "OR", "A", "02", "A", "2025-03-01", "002", "0", "EUR", "10"],
            ["0004", "OR", "A", "99", "A", "2025-04-01", "999", "-12.50", "EUR", "10"],
            ["", "", "", "", "", "", "", "", "", ""],
        ])
        self.write(CUSTOMERS, ["CUSTOMER", "INDUSTRY"],
                   [["001", ""], ["002", "I1"], ["003", "I3"], ["", "I2"]])
        self.write(REASONS, ["SDDOCUMENTREASON", "SDDOCUMENTREASON_TEXT"],
                   [["01", ""], ["02", "Sonderfall"], ["03", "Unused"], ["", "Empty key"]])
        self.write(INDUSTRIES, ["INDUSTRY", "INDUSTRY_TEXT"],
                   [["I1", ""], ["I2", "Unused"], ["I3", "Unused"], ["", "Empty key"]])
        result = self.run_script()
        self.assertEqual(result.returncode, 0, result.stderr)
        orders = self.read(self.output, ORDERS)
        customers = self.read(self.output, CUSTOMERS)
        reasons = self.read(self.output, REASONS)
        industries = self.read(self.output, INDUSTRIES)
        self.assertEqual(len(orders), 5)
        self.assertRegex(orders[0]["SALESORDER"], r"^SO[0-9]{12}$")
        self.assertEqual(orders[0]["SOLDTOPARTY"], "")
        self.assertEqual(orders[0]["SDDOCUMENTREASON"], "")
        self.assertEqual(orders[0]["TOTALNETAMOUNT"], "")
        self.assertTrue(all(value == "" for value in orders[4].values()))
        self.assertEqual(len(customers), 2)
        self.assertEqual(customers[0]["CUSTOMER"], orders[1]["SOLDTOPARTY"])
        self.assertEqual(customers[0]["INDUSTRY"], "")
        self.assertEqual(len(reasons), 2)
        self.assertEqual(reasons[0]["SDDOCUMENTREASON"], orders[1]["SDDOCUMENTREASON"])
        self.assertEqual(reasons[0]["SDDOCUMENTREASON_TEXT"], "")
        self.assertEqual(len(industries), 1)
        self.assertEqual(industries[0]["INDUSTRY"], customers[1]["INDUSTRY"])
        self.assertEqual(industries[0]["INDUSTRY_TEXT"], "")
        self.assertNotIn(orders[3]["SOLDTOPARTY"], {r["CUSTOMER"] for r in customers})
        self.assertNotIn(orders[3]["SDDOCUMENTREASON"],
                         {r["SDDOCUMENTREASON"] for r in reasons})

    def test_no_orders_export_header_only_reference_tables(self):
        self.write(ORDERS, ORDER_COLUMNS, [])
        result = self.run_script()
        self.assertEqual(result.returncode, 0, result.stderr)
        for name in (ORDERS, CUSTOMERS, REASONS, INDUSTRIES):
            self.assertEqual(self.read(self.output, name), [])

    def test_retains_customer_with_unmatched_industry(self):
        self.write(CUSTOMERS, ["CUSTOMER", "INDUSTRY"], [["001", "MISSING"]])
        result = self.run_script()
        self.assertEqual(result.returncode, 0, result.stderr)
        customers = self.read(self.output, CUSTOMERS)
        self.assertEqual(len(customers), 1)
        self.assertRegex(customers[0]["INDUSTRY"], r"^I[0-9]{12}$")
        self.assertEqual(self.read(self.output, INDUSTRIES), [])
        self.assertEqual(len(self.read(self.output, ORDERS)), 6)

    def test_rejects_conflicting_referenced_lookup_descriptions(self):
        for name, key, text, value in (
            (REASONS, "SDDOCUMENTREASON", "SDDOCUMENTREASON_TEXT", "01"),
            (INDUSTRIES, "INDUSTRY", "INDUSTRY_TEXT", "I1"),
        ):
            with self.subTest(table=name):
                original = (self.source / name).read_bytes()
                self.write(name, [key, text], [[value, ""], [value, "Conflicting"]])
                result = self.run_script()
                self.assertNotEqual(result.returncode, 0)
                self.assertIn("conflicting", result.stderr)
                self.assertNotIn("Conflicting", result.stderr)
                self.assertFalse(self.output.exists())
                (self.source / name).write_bytes(original)

    def test_preserves_identical_referenced_lookup_duplicates(self):
        self.write(REASONS, ["SDDOCUMENTREASON", "SDDOCUMENTREASON_TEXT"],
                   [["01", ""], ["01", ""], ["03", "Unused"]])
        result = self.run_script()
        self.assertEqual(result.returncode, 0, result.stderr)
        reasons = self.read(self.output, REASONS)
        self.assertEqual(len(reasons), 2)
        self.assertEqual(reasons[0], reasons[1])

    def test_excluded_lookup_rows_are_still_validated(self):
        for name in (REASONS, INDUSTRIES):
            with self.subTest(table=name):
                original = (self.source / name).read_bytes()
                with (self.source / name).open("a", encoding="utf-8") as stream:
                    stream.write("UNREFERENCED;Unused;EXTRA_TEST_VALUE\n")
                result = self.run_script()
                self.assertNotEqual(result.returncode, 0)
                self.assertIn("Malformed CSV row", result.stderr)
                self.assertNotIn("EXTRA_TEST_VALUE", result.stderr)
                self.assertFalse(self.output.exists())
                (self.source / name).write_bytes(original)

    def test_changes_to_excluded_lookup_rows_prevent_publication(self):
        spec = importlib.util.spec_from_file_location("example_dataset", SCRIPT)
        module = importlib.util.module_from_spec(spec)
        spec.loader.exec_module(module)
        collect = module.collect_values
        for name in (REASONS, INDUSTRIES):
            with self.subTest(table=name):
                original = (self.source / name).read_bytes()

                def change_after_collection(*args):
                    result = collect(*args)
                    path = self.source / name
                    path.write_bytes(path.read_bytes().replace(b"Unused", b"Changed"))
                    return result

                with patch.object(module, "collect_values", side_effect=change_after_collection):
                    with self.assertRaisesRegex(ValueError, "changed"):
                        module.transform(self.source, self.output, ";", ".", 100, 10_000_000)
                self.assertFalse(self.output.exists())
                self.assertEqual(list(self.root.glob(".example-dataset-*")), [])
                (self.source / name).write_bytes(original)

    def test_rejects_input_output_overlap(self):
        for output in (self.source, self.source / "nested", self.root):
            self.output = output
            self.assertNotEqual(self.run_script().returncode, 0)

    def test_rejects_missing_file_without_partial_output(self):
        (self.source / INDUSTRIES).unlink()
        self.assertNotEqual(self.run_script().returncode, 0)
        self.assertFalse(self.output.exists())

    def test_rejects_unknown_columns_without_exposing_values(self):
        self.write(CUSTOMERS, ["CUSTOMER", "INDUSTRY", "EXTRA_FIELD"],
                   [["001", "I1", "TEST_MARKER"]])
        result = self.run_script()
        self.assertNotEqual(result.returncode, 0)
        self.assertNotIn("TEST_MARKER", result.stdout + result.stderr)
        self.assertFalse(self.output.exists())

    def test_rejects_inconsistent_order_headers(self):
        rows = self.read(self.source, ORDERS)
        rows[1]["TOTALNETAMOUNT"] = "121.50"
        self.write(ORDERS, ORDER_COLUMNS, [[r[c] for c in ORDER_COLUMNS] for r in rows])
        result = self.run_script()
        self.assertNotEqual(result.returncode, 0)
        self.assertIn("conflicting header", result.stderr)
        self.assertFalse(self.output.exists())

    def test_rejects_invalid_and_nonfinite_amounts_without_exposing_values(self):
        for invalid in ("INVALID_TEST_AMOUNT", "NaN", "Infinity"):
            with self.subTest(amount=invalid):
                rows = self.read(self.source, ORDERS)
                rows[0]["TOTALNETAMOUNT"] = invalid
                self.write(ORDERS, ORDER_COLUMNS, [[r[c] for c in ORDER_COLUMNS] for r in rows])
                result = self.run_script()
                self.assertNotEqual(result.returncode, 0)
                self.assertNotIn(invalid, result.stdout + result.stderr)
                self.assertFalse(self.output.exists())

    def test_preserves_header_only_tables(self):
        for name, fields in (
            (ORDERS, ORDER_COLUMNS), (CUSTOMERS, ["CUSTOMER", "INDUSTRY"]),
            (REASONS, ["SDDOCUMENTREASON", "SDDOCUMENTREASON_TEXT"]),
            (INDUSTRIES, ["INDUSTRY", "INDUSTRY_TEXT"]),
        ):
            self.write(name, fields, [])
        result = self.run_script()
        self.assertEqual(result.returncode, 0, result.stderr)
        for name in (ORDERS, CUSTOMERS, REASONS, INDUSTRIES):
            self.assertEqual(self.read(self.output, name), [])

    def test_rejects_malformed_rows(self):
        with (self.source / CUSTOMERS).open("a", encoding="utf-8") as stream:
            stream.write("004;I1;EXTRA_TEST_VALUE\n")
        result = self.run_script()
        self.assertNotEqual(result.returncode, 0)
        self.assertNotIn("EXTRA_TEST_VALUE", result.stderr)
        self.assertFalse(self.output.exists())

    def test_decimal_comma_input(self):
        rows = self.read(self.source, ORDERS)
        for row in rows:
            row["TOTALNETAMOUNT"] = row["TOTALNETAMOUNT"].replace(".", ",")
        self.write(ORDERS, ORDER_COLUMNS, [[r[c] for c in ORDER_COLUMNS] for r in rows])
        result = self.run_script("--decimal-mark", ",")
        self.assertEqual(result.returncode, 0, result.stderr)
        rows = self.read(self.output, ORDERS)
        self.assertEqual(rows[0]["TOTALNETAMOUNT"], rows[2]["TOTALNETAMOUNT"])
        self.assertNotIn(",", rows[0]["TOTALNETAMOUNT"])

    def test_rejects_changes_between_validation_and_export(self):
        spec = importlib.util.spec_from_file_location("example_dataset", SCRIPT)
        module = importlib.util.module_from_spec(spec)
        spec.loader.exec_module(module)
        collect = module.collect_values

        def change_after_collection(*args):
            result = collect(*args)
            path = self.source / ORDERS
            path.write_bytes(path.read_bytes().replace(b"2025-01-01", b"2025-01-02"))
            return result

        with patch.object(module, "collect_values", side_effect=change_after_collection):
            with self.assertRaisesRegex(ValueError, "changed"):
                module.transform(self.source, self.output, ";", ".", 100, 10_000_000)
        self.assertFalse(self.output.exists())
        self.assertEqual(list(self.root.glob(".example-dataset-*")), [])

    def test_rejects_fractional_cent_and_excessive_range_arguments(self):
        for option, value in (
            ("--min-amount", "1.00000000000000000000000000001"),
            ("--max-amount", "1e100"),
        ):
            result = self.run_script(option, value)
            self.assertNotEqual(result.returncode, 0)
            self.assertNotIn("Traceback", result.stderr)
            self.assertFalse(self.output.exists())

    def test_tiny_finite_amounts_are_mapped_without_context_underflow(self):
        rows = self.read(self.source, ORDERS)
        rows[0]["TOTALNETAMOUNT"] = rows[1]["TOTALNETAMOUNT"] = "1e-1000030"
        self.write(ORDERS, ORDER_COLUMNS, [[r[c] for c in ORDER_COLUMNS] for r in rows])
        result = self.run_script()
        self.assertEqual(result.returncode, 0, result.stderr)
        amount = Decimal(self.read(self.output, ORDERS)[0]["TOTALNETAMOUNT"])
        self.assertGreater(amount, 0)

    def test_bad_utf8_diagnostics_do_not_echo_input_bytes(self):
        (self.source / CUSTOMERS).write_bytes(b"CUSTOMER;INDUSTRY\n001;\xff\n")
        result = self.run_script()
        self.assertNotEqual(result.returncode, 0)
        self.assertNotIn("0xff", result.stderr)
        self.assertNotIn("Traceback", result.stderr)
        self.assertFalse(self.output.exists())

    def test_rejects_input_file_symlinks(self):
        path = self.source / INDUSTRIES
        outside = self.root / "other.csv"
        path.replace(outside)
        path.symlink_to(outside)
        self.assertNotEqual(self.run_script().returncode, 0)
        self.assertFalse(self.output.exists())

    def test_supports_comma_input_and_empty_output_directory(self):
        for name in (ORDERS, CUSTOMERS, REASONS, INDUSTRIES):
            rows = self.read(self.source, name)
            self.write(name, list(rows[0]), [list(r.values()) for r in rows], delimiter=",")
        self.output.mkdir()
        result = self.run_script("--delimiter", ",")
        self.assertEqual(result.returncode, 0, result.stderr)
        self.assertTrue((self.output / ORDERS).is_file())
        self.assertEqual(len(self.read(self.output, ORDERS)), 6)

    def test_amount_capacity_failure_leaves_no_output(self):
        self.write(ORDERS, ORDER_COLUMNS, [
            ["1", "OR", "A", "01", "A", "2025-01-01", "001", "10", "EUR", "10"],
            ["2", "OR", "A", "01", "A", "2025-01-02", "001", "20", "EUR", "10"],
        ])
        result = self.run_script("--min-amount", "1.00", "--max-amount", "1.00")
        self.assertNotEqual(result.returncode, 0)
        self.assertFalse(self.output.exists())

    def test_replacements_are_unique_and_exclude_original_amounts(self):
        self.write(ORDERS, ORDER_COLUMNS, [
            ["1", "OR", "A", "01", "A", "2025-01-01", "001", "1.00", "EUR", "10"],
            ["2", "OR", "A", "01", "A", "2025-01-02", "001", "1.01", "EUR", "10"],
        ])
        result = self.run_script("--min-amount", "1.00", "--max-amount", "1.03")
        self.assertEqual(result.returncode, 0, result.stderr)
        amounts = {r["TOTALNETAMOUNT"] for r in self.read(self.output, ORDERS)}
        self.assertEqual(amounts, {"1.02", "1.03"})


if __name__ == "__main__":
    unittest.main()
