import copy
import unicodedata

import nh3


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


# Rich text (CKEditor) HTML allowlist: nh3 (ammonia) defaults + a few generic additions for CKEditor
RICH_TEXT_ALLOWED_TAGS = nh3.ALLOWED_TAGS | {"address", "tfoot"}
RICH_TEXT_ALLOWED_ATTRIBUTES = copy.deepcopy(nh3.ALLOWED_ATTRIBUTES)
# nh3 generic defaults (title, lang) + any style & class: CSS can't execute JavaScript (in modern browsers)
RICH_TEXT_ALLOWED_ATTRIBUTES["*"] = {"style", "class", "title", "lang"}
RICH_TEXT_ALLOWED_ATTRIBUTES["a"] |= {"target", "name"}  # links in a new tab, footnote anchors
RICH_TEXT_ALLOWED_URL_SCHEMES = nh3.ALLOWED_URL_SCHEMES | {"data"}  # data: restricted to images, see below


def _rich_text_attribute_filter(tag, attribute, value):
    """
    data: URLs are only allowed for images (base64 images pasted in the editor), never for links
    """
    if attribute in ("href", "src") and value.strip().lower().startswith("data:"):
        if not (tag == "img" and attribute == "src" and value.strip().lower().startswith("data:image/")):
            return None
    return value


def sanitize_html(html):
    """
    Clean the HTML of a rich text field (CKEditor): remove the tags, attributes & URLs outside the allowlist
    (e.g. <script>, onerror="...", javascript:...) to avoid a stored-XSS (the HTML is rendered as is by the frontend)
    """
    if not html:
        return html
    return nh3.clean(
        html,
        tags=RICH_TEXT_ALLOWED_TAGS,
        attributes=RICH_TEXT_ALLOWED_ATTRIBUTES,
        url_schemes=RICH_TEXT_ALLOWED_URL_SCHEMES,
        attribute_filter=_rich_text_attribute_filter,
    )
