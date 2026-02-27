from django.shortcuts import render
from .utils import xml_response
from django.http import HttpResponse
from .models import Record
import xml.etree.ElementTree as ET
from django.views.decorators.csrf import csrf_exempt

@csrf_exempt
def create_record(request):
    if request.method == "POST":
        tree = ET.fromstring(request.body)
        title = tree.find("title").text
        description = tree.find("description").text

        record = Record.objects.create(
            title = title,
            description = description
        )

        return xml_response({
            "message": "Record created",
            "id": record.id
        }, status=201)
    
    return xml_response({"error": "Invalid request"}, status=400)


def read_records(request):
    records = Record.objects.all()
    root = ET.Element("records")

    for record in records:
        items = ET.SubElement(root, "record")
        ET.SubElement(items, "id").text = str(record.id)
        ET.SubElement(items, "title").text = str(record.title)
        ET.SubElement(items, "description").text = str(record.description)
    
    xml_str = ET.tostring(root, encoding="utf-8")
    return HttpResponse(xml_str, content_type="application/xml")


@csrf_exempt
def update_record(request, record_id):
    if request.method == "PUT":
        try:
            record = Record.objects.get(id=record_id)
            tree = ET.fromstring(request.body)
            record.title = tree.find("title").text
            record.description = tree.find("description").text
            record.save()
            return xml_response({"message": "Updated successfully"})
        except Record.DoesNotExist:
            return xml_response({"error": "Record not found"}, status=404)
        
    return xml_response({"error": "Invalid request"}, status=400)


@csrf_exempt
def delete_record(request, record_id):
    if request.method == "DELETE":
        try:
            record = Record.objects.get(id=record_id)
            record.delete()
            return xml_response({"message": "Deleted Successfully"})

        except Record.DoesNotExist:
            return xml_response({"error": "Record not found"}, status=404)
    
    return xml_response({"error": "Invalid request"}, status=400)


