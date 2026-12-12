import openpyxl
from openpyxl.styles import PatternFill


def read_excel(file_path, sheet_name):
    workbook = openpyxl.load_workbook(file_path)
    sheet = workbook[sheet_name]
    data = []
    for row in sheet.iter_rows(values_only=True):
        data.append(list(row))
    return data


def write_excel(file_path, sheet_name, data):
    workbook = openpyxl.load_workbook(file_path)
    sheet = workbook[sheet_name]
    for row in data:
        sheet.append(row)
    workbook.save(file_path)


def highlight_cell(file_path, sheet_name, cell_address, color):
    workbook = openpyxl.load_workbook(file_path)
    sheet = workbook[sheet_name]
    cell = sheet[cell_address]
    fill = PatternFill(start_color=color, end_color=color, fill_type="solid")
    cell.fill = fill
    workbook.save(file_path)


def get_cell_value(file_path, sheet_name, cell_address):
    workbook = openpyxl.load_workbook(file_path)
    sheet = workbook[sheet_name]
    cell = sheet[cell_address]
    return cell.value

def get_row_count(file_path, sheet_name):
    workbook = openpyxl.load_workbook(file_path)
    sheet = workbook[sheet_name]
    return sheet.max_row

def get_column_count(file_path, sheet_name):
    workbook = openpyxl.load_workbook(file_path)
    sheet = workbook[sheet_name]
    return sheet.max_column

def read_data_as_dict(file_path, sheet_name):
    workbook = openpyxl.load_workbook(file_path)
    sheet = workbook[sheet_name]
    data = []
    headers = [cell.value for cell in sheet[1]]
    for row in sheet.iter_rows(min_row=2, values_only=True):
        row_dict = {headers[i]: row[i] for i in range(len(headers))}
        data.append(row_dict)
    return data

def read_data_as_dict_with_headers(file_path, sheet_name):
    workbook = openpyxl.load_workbook(file_path)
    sheet = workbook[sheet_name]
    data = []
    headers = [cell.value for cell in sheet[1]]
    for row in sheet.iter_rows(min_row=2, values_only=True):
        row_dict = {headers[i]: row[i] for i in range(len(headers))}
        data.append(row_dict)
    return data

def read_data_as_dict_with_custom_headers(file_path, sheet_name, custom_headers):
    workbook = openpyxl.load_workbook(file_path)
    sheet = workbook[sheet_name]
    data = []
    for row in sheet.iter_rows(min_row=2, values_only=True):
        row_dict = {custom_headers[i]: row[i] for i in range(len(custom_headers))}
        data.append(row_dict)
    return data

def read_data(file_path, sheet_name, start_row=1, end_row=None, start_col=1, end_col=None):
    workbook = openpyxl.load_workbook(file_path)
    sheet = workbook[sheet_name]
    data = []
    if end_row is None:
        end_row = sheet.max_row
    if end_col is None:
        end_col = sheet.max_column
    for row in sheet.iter_rows(min_row=start_row, max_row=end_row, min_col=start_col, max_col=end_col, values_only=True):
        data.append(list(row))
    return data

def write_data(file_path, sheet_name, data, start_row=1, start_col=1):
    workbook = openpyxl.load_workbook(file_path)
    sheet = workbook[sheet_name]
    for i, row in enumerate(data):
        for j, value in enumerate(row):
            sheet.cell(row=start_row + i, column=start_col + j, value=value)
    workbook.save(file_path)


