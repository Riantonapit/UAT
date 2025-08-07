import openpyxl

class ExcelReader:
    def __init__(self, file_path, sheet_name="UAT"):
        self.file_path = file_path
        self.sheet_name = sheet_name

    def get_test_cases(self):
        workbook = openpyxl.load_workbook(self.file_path)
        sheet = workbook[self.sheet_name]

        test_cases = []
        for row in sheet.iter_rows(min_row=2, values_only=True):
            # Sesuaikan indeks kolom dengan struktur file Excel
            # Misal:
            # Column A: Trip Type
            # Column B: Passenger
            # Column C: Class
            # Column D: Adult
            # Column E: Child
            # Column F: Infant
            # Column G: Origin
            # Column H: Destination
            # Column I: Depart Date
            # Column J: Return Date
            trip_type = row[0]
            seat_class = row[2].lower()
            adult = int(row[3] or 0)
            child = int(row[4] or 0)
            infant = int(row[5] or 0)
            origin = row[6]
            destination = row[7]
            depart_date = str(row[8])
            return_date = str(row[9]) if row[9] else None

            test_cases.append({
                "trip_type": trip_type,
                "seat_class": seat_class,
                "adult": adult,
                "child": child,
                "infant": infant,
                "origin": origin,
                "destination": destination,
                "depart_date": depart_date,
                "return_date": return_date
            })
        return test_cases
