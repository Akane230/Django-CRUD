import xml.etree.ElementTree as ET
from django.http import HttpResponse

def xml_response(data, status=200):
    root = ET.Element("response")

    for key, value in data.items():
        child = ET.SubElement(root, key)
        child.text = str(value)

    xml_str = ET.tostring(root, encoding="utf-8")
    return HttpResponse(xml_str, content_type="application/xml", status=status)