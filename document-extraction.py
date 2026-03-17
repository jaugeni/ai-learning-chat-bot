from docling.document_converter import DocumentConverter
from utils.sitemap import get_sitemap_urls

converter = DocumentConverter()


class DocumentExtraction:
    def __init__(self, url: str):
        self.url = url

    def convert_document_to_json(self):

        result = converter.convert(self.url)

        document = result.document
        json_output = document.export_to_dict()

        return json_output


# --------------------------------------------------------------
# Scrape multiple pages using the sitemap
# --------------------------------------------------------------

sitemap_urls = get_sitemap_urls("https://ds4sd.github.io/docling/")
conv_results_iter = converter.convert_all(sitemap_urls)

docs = []
for result in conv_results_iter:
    if result.document:
        document = result.document
        docs.append(document)
