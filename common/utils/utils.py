import unicodedata


def normalize_string(text) -> str:
    if text:
        return str(text).replace(" ", "").replace("\xa0", "")
    return text


TYPOGRAPHIC_QUOTES_TO_STRAIGHT_QUOTES = str.maketrans(
    {
        "\u2018": "'",  # ‘
        "\u2019": "'",  # ’
        "\u201c": '"',  # “
        "\u201d": '"',  # ”
    }
)


def normalize_geo_label(value):
    """
    Normalize a geo label coming from an external dataset (e.g. a PAT name)
    1. typographic quotes → straight quotes (’ ‘ → ', “ ” → "): same convention as the other geo data (communes, EPCI...)
    2. remove the leading & trailing whitespace
    3. Unicode NFC normalization (e.g. "e" + combining accent → "é")
    """
    if not isinstance(value, str):
        return value
    value = value.translate(TYPOGRAPHIC_QUOTES_TO_STRAIGHT_QUOTES)
    value = value.strip()
    return unicodedata.normalize("NFC", value)


def add_validation_error(dict, key, value):
    """
    Build a dictionary of validation errors
    {"field1": ["error1", "error2"], "field2": ["error1"]}
    """
    if key not in dict:
        dict[key] = value
    else:
        if type(dict[key]) is list:
            dict[key] += [value]
        if type(dict[key]) is str:
            dict[key] = [dict[key], value]
    return dict


def merge_validation_errors(dict1, *args):
    """
    Merge multiple validation error dictionaries
    """
    for dict2 in args:
        for key, value in dict2.items():
            dict1 = add_validation_error(dict1, key, value)
    return dict1
