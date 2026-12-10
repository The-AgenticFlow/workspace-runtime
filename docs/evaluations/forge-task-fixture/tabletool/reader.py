import csv
import io


def load_rows(text):
    return list(csv.DictReader(io.StringIO(text)))
