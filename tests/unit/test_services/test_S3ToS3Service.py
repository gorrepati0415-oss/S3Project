import unittest
from unittest.mock import patch, MagicMock
from io import BytesIO
import pandas as pd
from src.service.s3_to_s3_service import S3ToS3Service

# ---------------- Demo S3 Event ----------------
demo_event = {
    "Records": [
        {
            "s3": {
                "object": {
                    "key": "source/sample.csv"
                }
            }
        }
    ]
}

# ---------------- Demo CSV content ----------------
demo_csv = "id,name,amount\n1,Alice,100\n2,Bob,200\n"

class TestS3ToS3Service(unittest.TestCase):

    # ---------- TEST __init__ ----------
    @patch("src.service.s3_to_s3_service.boto3.client")
    @patch("src.service.s3_to_s3_service.Config")
    def test_init_attributes(self, mock_config, mock_boto_client):

        # ---- Mock Config values ----
        mock_config.source_bucket = "source-bucket"
        mock_config.destination_bucket = "dest-bucket"
        mock_config.destination_folder = "output/"

        # ---- Mock boto3 client ----
        mock_boto_client.return_value = MagicMock()

        service = S3ToS3Service(demo_event)

        # ---- Assertions ----
        self.assertEqual(service.source_bucket, "source-bucket")
        self.assertEqual(service.destination_bucket, "dest-bucket")
        self.assertEqual(service.source_key, "source/sample.csv")
        self.assertEqual(service.destination_key, "output/sample.csv")
        self.assertIsNone(service.df)

    # ---------- TEST read() ----------
    @patch("src.service.s3_to_s3_service.boto3.client")
    @patch("src.service.s3_to_s3_service.Config")
    def test_read_populates_df(self, mock_config, mock_boto_client):
        """
        Test that read() reads CSV from S3 and populates self.df
        """

        # ---- Mock Config values ----
        mock_config.source_bucket = "source-bucket"
        mock_config.destination_bucket = "dest-bucket"
        mock_config.destination_folder = "output/"

        # ---- Mock boto3 S3 client ----
        mock_s3 = MagicMock()
        mock_boto_client.return_value = mock_s3

        # Mock get_object to return our demo CSV
        mock_s3.get_object.return_value = {
            "Body": BytesIO(demo_csv.encode("utf-8"))
        }

        # ---- Create service and call read() ----
        service = S3ToS3Service(demo_event)
        service.read()

        # ---- Assertions ----
        self.assertIsInstance(service.df, pd.DataFrame)
        self.assertEqual(len(service.df), 2)
        self.assertListEqual(list(service.df.columns), ["id", "name", "amount"])
        self.assertEqual(service.df["name"].iloc[0], "Alice")
        self.assertEqual(service.df["amount"].iloc[1], 200)

if __name__ == "__main__":
    unittest.main()
