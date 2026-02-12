import azure.functions as func
import json
from app.services.adls_service import upload_to_adls, list_files_from_adls


app = func.FunctionApp(http_auth_level=func.AuthLevel.ANONYMOUS)


@app.route(route="files/upload", methods=["POST"])
def upload_file(req: func.HttpRequest) -> func.HttpResponse:
    try:
        file = req.files.get("file")
        if not file:
            return func.HttpResponse(
                "No file received",
                status_code=400
            )

        upload_to_adls(
            path="raw/uploads",
            filename=file.filename,
            data=file.stream.read()
        )

        return func.HttpResponse(
            json.dumps({"status": "uploaded", "filename": file.filename}),
            mimetype="application/json"
        )

    except Exception as e:
        return func.HttpResponse(
            str(e),
            status_code=500
        )


@app.route(route="files/list", methods=["GET"])
def list_files(req: func.HttpRequest) -> func.HttpResponse:
    try:
        files = list_files_from_adls("vinayak_mehra/gold")

        return func.HttpResponse(
            json.dumps({"files": files}),
            mimetype="application/json"
        )

    except Exception as e:
        return func.HttpResponse(
            str(e),
            status_code=500
        )


@app.route(route="cortex_http", auth_level=func.AuthLevel.FUNCTION)
def cortex_http(req: func.HttpRequest) -> func.HttpResponse:
    logging.info('Python HTTP trigger function processed a request.')

    name = req.params.get('name')
    if not name:
        try:
            req_body = req.get_json()
        except ValueError:
            pass
        else:
            name = req_body.get('name')

    if name:
        return func.HttpResponse(f"Hello, {name}. This HTTP triggered function executed successfully.")
    else:
        return func.HttpResponse(
             "This HTTP triggered function executed successfully. Pass a name in the query string or in the request body for a personalized response.",
             status_code=200
        )