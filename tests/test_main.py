from pathlib import Path

import pytest

from main import (
    create_safe_filename,
    generate_qr_code,
    is_valid_url,
)


@pytest.mark.parametrize(
    "url",
    [
        "https://www.njit.edu",
        "http://example.com",
        "https://github.com/example/project",
    ],
)
def test_valid_urls(url: str) -> None:
    assert is_valid_url(url) is True


@pytest.mark.parametrize(
    "url",
    [
        "",
        "example.com",
        "www.njit.edu",
        "ftp://example.com",
        "not a url",
    ],
)
def test_invalid_urls(url: str) -> None:
    assert is_valid_url(url) is False


def test_create_safe_filename() -> None:
    filename = create_safe_filename(
        "https://www.njit.edu/admissions/graduate"
    )

    assert filename == "www_njit_edu_admissions_graduate.png"


def test_create_safe_filename_with_query_string() -> None:
    filename = create_safe_filename(
        "https://example.com/search?q=docker"
    )

    assert filename == "example_com_search.png"


def test_generate_qr_code(tmp_path: Path) -> None:
    output_path = generate_qr_code(
        url="https://www.njit.edu",
        output_directory=tmp_path,
    )

    assert output_path.exists()
    assert output_path.is_file()
    assert output_path.suffix == ".png"
    assert output_path.stat().st_size > 0


def test_generate_qr_code_with_custom_colors(
    tmp_path: Path,
) -> None:
    output_path = generate_qr_code(
        url="https://example.com",
        output_directory=tmp_path,
        fill_color="navy",
        back_color="white",
    )

    assert output_path.exists()


def test_generate_qr_code_rejects_invalid_url(
    tmp_path: Path,
) -> None:
    with pytest.raises(ValueError, match="Invalid URL"):
        generate_qr_code(
            url="invalid-url",
            output_directory=tmp_path,
        )