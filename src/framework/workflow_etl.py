from src.service.s3_file_add_cols import S3ToFileAdd
from src.service.s3_to_s3_cleaned_data import S3ToS3CleanedData
from src.service.s3_to_s3_service import S3ToS3Service


class WorkFlowEtl:
    def __init__(self,event):
        self.event = event

    # def run(self):
        # service = S3ToS3Service(self.event)
        # service.read()
        # service.transform()
        # service.load()


        # service = S3ToS3CleanedData(self.event)
        # service.read()
        # service.transform()
        # service.load()

