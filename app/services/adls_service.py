from azure.storage.filedatalake import DataLakeServiceClient
import os


def get_file_system_client():
    account_name = os.getenv("ADLS_ACCOUNT_NAME")
    account_key = os.getenv("ADLS_ACCOUNT_KEY")
    file_system = os.getenv("ADLS_FILE_SYSTEM")

    if not account_name or not account_key or not file_system:
        raise ValueError("ADLS environment variables are not set")

    service = DataLakeServiceClient(
        account_url=f"https://{account_name}.dfs.core.windows.net",
        credential=account_key
    )

    return service.get_file_system_client(file_system)


def upload_to_adls(path: str, filename: str, data: bytes):
    fs_client = get_file_system_client()

    directory_client = fs_client.get_directory_client(path)
    try:
        directory_client.get_directory_properties()
    except Exception:
        directory_client.create_directory()

    file_client = directory_client.create_file(filename)
    file_client.append_data(data, 0, len(data))
    file_client.flush_data(len(data))


def list_files_from_adls(path: str):
    fs_client = get_file_system_client()
    paths = fs_client.get_paths(path=path)

    return [p.name for p in paths if not p.is_directory]