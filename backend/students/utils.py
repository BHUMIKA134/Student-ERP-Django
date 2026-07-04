from reportlab.pdfgen import canvas



def create_student_pdf(response,student):


    pdf=canvas.Canvas(response)


    pdf.drawString(

        100,

        800,

        "Student ERP Report"

    )


    pdf.drawString(

        100,

        760,

        "Name : "+student.name

    )


    pdf.drawString(

        100,

        720,

        "Course : "+student.course

    )


    pdf.save()