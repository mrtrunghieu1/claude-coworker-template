"""Core utilities for the template package."""


def normalise_text(text: str) -> str:
    """Normalise whitespace in a string.

    Parameters
    ----------
    text:
        Input text.

    Returns
    -------
    str
        Text with leading/trailing whitespace removed and internal whitespace collapsed.

    Examples
    --------
    >>> normalise_text("  hello   world  ")
    'hello world'
    """
    if not isinstance(text, str):
        msg = f"text must be a string, got {type(text).__name__}"
        raise TypeError(msg)
    return " ".join(text.split())
