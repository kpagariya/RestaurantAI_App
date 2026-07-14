import os

from reportlab.lib import colors
from reportlab.lib.enums import TA_CENTER
from reportlab.lib.styles import getSampleStyleSheet
from reportlab.lib.units import inch
from reportlab.platypus import (
    SimpleDocTemplate,
    Paragraph,
    Spacer,
    Table,
    TableStyle,
    Image
)


def generate_pdf(menu_json):

    pdf_path = "Restaurant_Menu.pdf"

    doc = SimpleDocTemplate(
        pdf_path,
        rightMargin=20,
        leftMargin=20,
        topMargin=20,
        bottomMargin=20
    )

    styles = getSampleStyleSheet()

    # ----------------------------
    # Styles
    # ----------------------------

    title_style = styles["Heading1"]
    title_style.alignment = TA_CENTER
    title_style.textColor = colors.darkred

    heading_style = styles["Heading2"]
    heading_style.textColor = colors.darkblue

    normal_style = styles["BodyText"]

    story = []

    # ----------------------------
    # Restaurant Name
    # ----------------------------

    story.append(
        Paragraph(
            menu_json["restaurant_name"],
            title_style
        )
    )

    # ----------------------------
    # Tagline
    # ----------------------------

    if menu_json.get("tagline"):

        story.append(
            Paragraph(
                menu_json["tagline"],
                normal_style
            )
        )

    story.append(Spacer(1, 0.3 * inch))

    # ----------------------------
    # Categories
    # ----------------------------

    for category in menu_json["categories"]:

        story.append(
            Paragraph(
                category["category"],
                heading_style
            )
        )

        story.append(Spacer(1, 0.15 * inch))

        # ----------------------------
        # Menu Items
        # ----------------------------

        for item in category["items"]:

            # ----------------------------
            # Image
            # ----------------------------

            image_path = item.get("image")

            if image_path and os.path.exists(image_path):

                img = Image(
                    image_path,
                    width=80,
                    height=80
                )

            else:

                img = Paragraph(
                    "<font color='grey'>Image Not Available</font>",
                    normal_style
                )

            # ----------------------------
            # Menu Details
            # ----------------------------

            details = Paragraph(
                f"""
                <b>{item['name']}</b><br/>
                {item['description']}<br/><br/>
                <font color="green">
                ₹ {item['average_cost']}
                </font>
                """,
                normal_style
            )

            # ----------------------------
            # Create Table
            # ----------------------------

            table = Table(
                [[img, details]],
                colWidths=[90, 360]
            )

            table.setStyle(

                TableStyle([

                    ('BOX', (0, 0), (-1, -1), 0.5, colors.lightgrey),

                    ('INNERGRID', (0, 0), (-1, -1), 0.25, colors.whitesmoke),

                    ('BACKGROUND', (0, 0), (-1, -1), colors.white),

                    ('VALIGN', (0, 0), (-1, -1), 'MIDDLE'),

                    ('BOTTOMPADDING', (0, 0), (-1, -1), 10),

                    ('TOPPADDING', (0, 0), (-1, -1), 10),

                    ('LEFTPADDING', (0, 0), (-1, -1), 10),

                    ('RIGHTPADDING', (0, 0), (-1, -1), 10)

                ])

            )

            story.append(table)

            story.append(
                Spacer(
                    1,
                    0.20 * inch
                )
            )

    # ----------------------------
    # Generate PDF
    # ----------------------------

    doc.build(story)

    return pdf_path