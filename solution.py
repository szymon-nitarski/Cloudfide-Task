import re
import pandas

_LABEL_PATTERN = re.compile(r"[A-Za-z_]+")

_ROLE_PATTERN = re.compile(
    r"\s*[A-Za-z_]+(\s*[+\-*]\s*[A-Za-z_]+)+\s*"
)

def _is_valid_label(label) -> bool:
    return isinstance(label, str) and _LABEL_PATTERN.fullmatch(label) is not None

def add_virtual_column(
    df: pandas.DataFrame, role: str, new_column: str
) -> pandas.DataFrame:
    empty = pandas.DataFrame([])

    if not isinstance(df, pandas.DataFrame) or not isinstance(role, str):
        return empty

    if not _is_valid_label(new_column):
        return empty

    if not all(_is_valid_label(column) for column in df.columns):
        return empty

    if _ROLE_PATTERN.fullmatch(role) is None:
        return empty

    referenced_columns = _LABEL_PATTERN.findall(role)
    if not all(column in df.columns for column in referenced_columns):
        return empty

    result = df.copy()
    result[new_column] = df.eval(role)
    return result
