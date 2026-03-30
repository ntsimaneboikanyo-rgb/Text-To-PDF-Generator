# Import the required libraries
from reportlab.platypus import SimpleDocTemplate, Paragraph
from reportlab.lib.styles import getSampleStyleSheet


def textToPDF(user_input, report_name):
    # put that input into a paragraph in the pdf
    # creates the actual document
    user_doc = SimpleDocTemplate(report_name)
    user_styles = getSampleStyleSheet()  # gets styling stuff
    user_story = []  # list of components in the document
    user_story.append(Paragraph(user_input, user_styles["Normal"]))
    user_doc.build(user_story)
