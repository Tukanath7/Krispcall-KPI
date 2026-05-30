import pandas as pd
import logging
from pathlib import Path
from typing import Optional

# Configure logging
logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s - %(levelname)s - %(message)s"
)

logger = logging.getLogger(__name__)


def load_csv(
    file_path: str,
    *,
    encoding: str = "utf-8",
    delimiter: str = ",",
    dtype: Optional[dict] = None,
    parse_dates: Optional[list] = None,
    required_columns: Optional[list] = None,
    chunksize: Optional[int] = None,
) -> pd.DataFrame:
    """
    Production-grade CSV loader.

    Args:
        file_path: Path to CSV file
        encoding: File encoding
        delimiter: CSV delimiter
        dtype: Optional column dtypes
        parse_dates: Columns to parse as datetime
        required_columns: Columns that must exist
        chunksize: Read file in chunks

    Returns:
        pandas DataFrame
    """

    path = Path(file_path)

    if not path.exists():
        logger.error(f"File not found: {file_path}")
        raise FileNotFoundError(file_path)

    try:
        logger.info(f"Loading CSV: {file_path}")

        if chunksize:
            chunks = pd.read_csv(
                path,
                encoding=encoding,
                sep=delimiter,
                dtype=dtype,
                parse_dates=parse_dates,
                chunksize=chunksize,
            )

            df = pd.concat(chunks, ignore_index=True)

        else:
            df = pd.read_csv(
                path,
                encoding=encoding,
                sep=delimiter,
                dtype=dtype,
                parse_dates=parse_dates,
            )

        logger.info(f"Loaded {len(df)} rows")

        # Validate required columns
        if required_columns:
            missing = set(required_columns) - set(df.columns)

            if missing:
                raise ValueError(
                    f"Missing required columns: {missing}"
                )

        return df

    except pd.errors.EmptyDataError:
        logger.exception("CSV file is empty")
        raise

    except pd.errors.ParserError:
        logger.exception("CSV parsing failed")
        raise

    except Exception:
        logger.exception("Unexpected error while loading CSV")
        raise