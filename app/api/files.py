# from fastapi import APIRouter, UploadFile, File

# router = APIRouter(prefix="/api/v1/files", tags=["Files"])

# @router.post("/upload")
# async def upload_file(file: UploadFile = File(...)):
#     return {
#         "filename": file.filename,
#         "status": "file received"
#     }

# @router.get("/list")
# def list_files():
#     return {
#         "files": ["sample1.parquet", "sample2.parquet"]
#     }
# from azure.storage.filedatalake import DataLakeServiceClient
# import os

# def get_file_system_client():
#     account_name = os.getenv("ADLS_ACCOUNT_NAME")
#     account_key = os.getenv("ADLS_ACCOUNT_KEY")
#     file_system = os.getenv("ADLS_FILE_SYSTEM")

#     service = DataLakeServiceClient(
#         account_url=f"https://{account_name}.dfs.core.windows.net",
#         credential=account_key
#     )

#     return service.get_file_system_client(file_system)


# def upload_to_adls(path: str, filename: str, data: bytes):
#     fs_client = get_file_system_client()
#     directory = fs_client.get_directory_client(path)
#     file_client = directory.create_file(filename)

#     file_client.append_data(data, 0, len(data))
#     file_client.flush_data(len(data))


# def list_files_from_adls(path: str):
#     fs_client = get_file_system_client()
#     paths = fs_client.get_paths(path=path)

#     return [
#         p.name for p in paths
#         if not p.is_directory
#     ]
# from fastapi import APIRouter, UploadFile, File
# from app.services.adls_service import upload_to_adls, list_files_from_adls

# router = APIRouter(
#     prefix="/api/v1/files",
#     tags=["Files"]
# )

# @router.post("/upload")
# async def upload_file(file: UploadFile = File(...)):
#     data = await file.read()
#     upload_to_adls(
#         path="vinayak_mehra/gold",
#         filename=file.filename,
#         data=data
#     )
#     return {
#         "status": "uploaded",
#         "filename": file.filename
#     }

# @router.get("/list")
# def list_files():
#     files = list_files_from_adls("vinayak_mehra/gold")
#     return {
#         "files": files
#     } 