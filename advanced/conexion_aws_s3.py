import boto3

s3 = boto3.client("s3")
s3.upload_file("data.json", "mi-bucket", "data.json")

print("Archivo subido correctamente a S3.")
