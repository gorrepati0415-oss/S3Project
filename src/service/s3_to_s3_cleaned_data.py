from io import StringIO
from urllib.parse import unquote_plus

import boto3
import pandas
import pandas as pd

from src.commons import Config
from src.etl_abstract.Etlabstract import EtlAbstract


class S3ToS3CleanedData(EtlAbstract):

    def __init__(self, event):
        self.s3_client = boto3.client('s3')
        self.source_bucket = Config.source_bucket
        self.source_key = unquote_plus(
            event["Records"][0]["s3"]["object"]["key"]
        )

        self.destination_bucket=Config.destination_bucket
        self.destination_key = Config.destination_folder + self.source_key.split('/')[-1]
        self.df = None

    def read(self):
        response = self.s3_client.get_object(Bucket=self.source_bucket, Key=self.source_key)
        contents = response['Body'].read()
        decoded = contents.decode("latin-1")
        self.df = pd.read_csv(StringIO(decoded))

    def transform(self):
        self.df = self.df.dropna(subset=['Employee ID', 'Full Name'])
        mean_age=self.df['Age'].mean()
        self.df['Age'] =self.df['Age'].fillna(mean_age)
        self.df['Annual Salary'] = (
            self.df['Annual Salary']
            .astype(str)
            .str.replace('$', '', regex=False)
            .str.replace(',', '', regex=False)
            .str.strip()
        )

        # 2️⃣ Convert to numeric
        self.df['Annual Salary'] = pd.to_numeric(
            self.df['Annual Salary'], errors='coerce'
        )

        # 3️⃣ Drop rows where salary is still invalid
        self.df = self.df.dropna(subset=['Annual Salary'])

        # 4️⃣ Calculate median
        median_salary = self.df['Annual Salary'].median()

        # 5️⃣ (Optional) add median as a column
        self.df['median_annual_salary'] = median_salary

    def load(self):
        output_buffer=StringIO()
        self.df.to_csv(output_buffer, index=False)
        self.s3_client.put_object(
            Bucket=self.destination_bucket,
            Key=self.destination_key,
            Body=output_buffer.getvalue()
        )





