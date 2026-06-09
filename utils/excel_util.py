"""
excel_util.py – OpenPyXL wrapper for reading Excel test-data files.

The first row of every sheet is treated as a header row; its values
become the dictionary keys for every subsequent data row.

Usage:
    from utils.excel_util import ExcelReader

    reader = ExcelReader("testdata/FlipkartTestData.xlsx")
    rows   = reader.get_sheet_data("SearchTestData")
    # rows → [{"SearchTerm": "Samsung Galaxy", "MinResults": "1", ...}, ...]

    # For pytest @pytest.mark.parametrize use:
    params = reader.as_pytest_params("SearchTestData", keys=["SearchTerm"])
"""

from __future__ import annotations

import os
from typing import Any
import openpyxl
from utils.logger import get_logger

log = get_logger(__name__)


class ExcelReader:
    """Reads an .xlsx workbook and exposes its data as lists of dicts."""

    def __init__(self, file_path: str) -> None:
        if not os.path.exists(file_path):
            raise FileNotFoundError(f"Excel file not found: {file_path}")
        self._path = file_path
        self._wb   = openpyxl.load_workbook(file_path, data_only=True)
        log.info("Excel workbook loaded: %s | Sheets: %s", file_path, self._wb.sheetnames)

    # ── Public API ────────────────────────────────────────────────────────────

    def get_sheet_data(self, sheet_name: str) -> list[dict[str, str]]:
        """
        Return all data rows from *sheet_name* as a list of dicts.

        Args:
            sheet_name: Exact name of the worksheet.

        Returns:
            list[dict[str, str]]: One dict per data row (header row is skipped).

        Raises:
            KeyError: If the sheet does not exist.
        """
        if sheet_name not in self._wb.sheetnames:
            raise KeyError(
                f"Sheet '{sheet_name}' not found. "
                f"Available: {self._wb.sheetnames}"
            )

        ws      = self._wb[sheet_name]
        rows    = list(ws.iter_rows(values_only=True))
        if not rows:
            log.warning("Sheet '%s' is empty.", sheet_name)
            return []

        headers = [str(h).strip() if h is not None else f"col_{i}"
                   for i, h in enumerate(rows[0])]

        data: list[dict[str, str]] = []
        for row in rows[1:]:
            row_dict = {
                headers[i]: (str(cell).strip() if cell is not None else "")
                for i, cell in enumerate(row)
            }
            data.append(row_dict)

        log.info("Read %d data rows from sheet '%s'.", len(data), sheet_name)
        return data

    def as_pytest_params(
        self,
        sheet_name: str,
        keys: list[str] | None = None,
    ) -> list[Any]:
        """
        Convert sheet data into a list suitable for @pytest.mark.parametrize.

        Args:
            sheet_name: Sheet to read.
            keys:       Column names to include. None → all columns.

        Returns:
            list: Each element is a single value (1 key) or a tuple (multiple keys).
        """
        rows = self.get_sheet_data(sheet_name)
        if not rows:
            return []

        if keys is None:
            keys = list(rows[0].keys())

        params = []
        for row in rows:
            values = [row.get(k, "") for k in keys]
            params.append(values[0] if len(values) == 1 else tuple(values))
        return params

    @property
    def sheet_names(self) -> list[str]:
        """Return list of all sheet names in the workbook."""
        return self._wb.sheetnames
