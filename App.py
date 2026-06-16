from flask import Flask, render_template, flash, request, session
from flask import render_template, redirect, url_for, request
import datetime

import mysql.connector

app = Flask(__name__)
app.config['SECRET_KEY'] = 'aaa'


@app.route("/")
def homepage():
    return render_template('index.html')


@app.route("/Home")
def Home():
    return render_template('index.html')


@app.route("/AdminLogin")
def AdminLogin():
    return render_template('AdminLogin.html')


@app.route("/UserLogin")
def UserLogin():
    return render_template('UserLogin.html')


@app.route("/NewUser")
def NewUser():
    return render_template('NewUser.html')


@app.route("/NewMedicine")
def NewMedicine():
    return render_template('NewMedicine.html')


@app.route("/adminlogin", methods=['GET', 'POST'])
def adminlogin():
    error = None
    if request.method == 'POST':
        if request.form['uname'] == 'admin' and request.form['password'] == 'admin':

            conn = mysql.connector.connect(user='root', password='', host='localhost', database='1medicinelabledb')
            cur = conn.cursor()
            cur.execute("SELECT * FROM regtb ")
            data = cur.fetchall()

            return render_template('AdminHome.html', data=data)

        else:
            return render_template('index.html', error=error)


@app.route("/AdminHome")
def AdminHome():

    conn = mysql.connector.connect(user='root', password='', host='localhost', database='1medicinelabledb')
    cur = conn.cursor()
    cur.execute("SELECT * FROM regtb")
    data = cur.fetchall()

    return render_template('AdminHome.html', data=data)


@app.route("/newmedi", methods=['GET', 'POST'])
def newmedi():
    if request.method == 'POST':
        uname = session['uname']
        dname = request.form['dname']
        mname = request.form['mname']
        tim = request.form['tim']
        qty = request.form['qty']

        info = request.form['info']

        file = request.files['file']
        file.save("static/upload/" + file.filename)

        conn = mysql.connector.connect(user='root', password='', host='localhost', database='1medicinelabledb')
        cursor = conn.cursor()
        cursor.execute(
            "INSERT INTO meditb VALUES ('','" + uname + "','" + dname + "','" + mname + "','" + tim + "','" + qty + "','" + info + "','" + file.filename + "')")
        conn.commit()
        conn.close()

        flash('Medicine info saved successfully')
        return MedicineInfo()





@app.route("/newuser", methods=['GET', 'POST'])
def newuser():
    if request.method == 'POST':
        name1 = request.form['name']
        gender1 = request.form['gender']
        Age = request.form['age']
        email = request.form['email']
        pnumber = request.form['phone']
        address = request.form['address']

        uname = request.form['uname']
        password = request.form['psw']

        conn = mysql.connector.connect(user='root', password='', host='localhost', database='1medicinelabledb')
        cursor = conn.cursor()
        cursor.execute(
            "INSERT INTO regtb VALUES ('" + name1 + "','" + gender1 + "','" + Age + "','" + email + "','" + pnumber + "','" + address + "','" + uname + "','" + password + "')")
        conn.commit()
        conn.close()

    return render_template('UserLogin.html')


@app.route("/userlogin", methods=['GET', 'POST'])
def userlogin():
    error = None
    if request.method == 'POST':
        username = request.form['uname']
        password = request.form['password']
        session['uname'] = request.form['uname']

        conn = mysql.connector.connect(user='root', password='', host='localhost', database='1medicinelabledb')
        cursor = conn.cursor()
        cursor.execute("SELECT * from regtb where username='" + username + "' and password='" + password + "'")
        data = cursor.fetchone()
        if data is None:
            flash('Username or Password is wrong')
            return render_template('UserLogin.html', data=data)

        else:
            conn = mysql.connector.connect(user='root', password='', host='localhost', database='1medicinelabledb')
            cur = conn.cursor()
            cur.execute("SELECT * FROM regtb where username='" + username + "' and password='" + password + "'")
            data = cur.fetchall()
            flash("you are successfully logged in")
            return render_template('UserHome.html', data=data)


@app.route("/UserHome")
def UserHome():
    username = session['uname']

    conn = mysql.connector.connect(user='root', password='', host='localhost', database='1medicinelabledb')
    cur = conn.cursor()
    cur.execute("SELECT * FROM regtb where username='" + username + "' ")
    data = cur.fetchall()

    return render_template('UserHome.html', data=data)


@app.route("/MedicineInfo")
def MedicineInfo():
    username = session['uname']
    conn = mysql.connector.connect(user='root', password='', host='localhost', database='1medicinelabledb')
    cur = conn.cursor()
    cur.execute("SELECT * FROM meditb where UserName='"+ username +"'")
    data = cur.fetchall()
    return render_template('MedicineInfo.html', data=data)


@app.route("/Remove", methods=['GET'])
def Remove():
    unmae = request.args.get('id')
    mname = request.args.get('mname')

    conn = mysql.connector.connect(user='root', password='', host='localhost', database='1medicinelabledb')
    cursor = conn.cursor()
    cursor.execute(
        "Delete from meditb  where  username='" + unmae + "' and MediName='" + mname + "'")
    conn.commit()
    conn.close()

    conn = mysql.connector.connect(user='root', password='', host='localhost', database='1medicinelabledb')
    cur = conn.cursor()
    cur.execute("SELECT * FROM meditb where username='" + unmae + "' ")
    data = cur.fetchall()
    flash("Removed Successful")
    return render_template('MedicinesInfo.html', data=data)


@app.route("/Camera")
def Camera():
    import cv2 as cv

    import easyocr

    import win32com.client as wincl
    speak = wincl.Dispatch("SAPI.SpVoice")
    font = cv.FONT_HERSHEY_SIMPLEX
    reader = easyocr.Reader(['en'])

    cap = cv.VideoCapture(0)
    import re

    frame_count = 0
    while (cap.isOpened()):
        hasFrame, frame = cap.read()
        if hasFrame:
            frame_count += 1
            print(frame_count)
            if frame_count % 5 == 0:  # process every other frame to save time
                img = frame
                result = reader.readtext(img)
                for detection in result:
                    text = detection[1]

                    text = re.sub(r"[^a-zA-Z0-9]", "", detection[1])
                    #print(text)
                    print(text)
                    #speak.Speak(text)

                    conn = mysql.connector.connect(user='root', password='', host='localhost', database='1medicinelabledb')
                    cur = conn.cursor()
                    cur.execute("SELECT * FROM meditb where MediName like '%" + text + "%' ")
                    data = cur.fetchone()
                    if data:
                        mname = data[3]
                        qty = data[5]
                        info = data[6]
                        time = data[4]
                        stext = "Medicine Name:" + mname + "Quantity:" + str(qty) + "Info" + str(info)+ "Time" + str(time)

                        speak.Speak(stext)
                        cv.destroyAllWindows()
                        cap.release()
                        return render_template('Predict.html')





            if cv.waitKey(1) & 0xFF == ord('q'):
                break

            cv.imshow('frame', frame)
        else:
            break

    cv.destroyAllWindows()
    cap.release()
    return render_template('Predict.html')



@app.route("/Predict")
def Predict():
    return render_template('Predict.html')

@app.route("/predict", methods=['GET', 'POST'])
def predict():
    if request.method == 'POST':
        file = request.files['file']
        file.save('static/upload/Test.jpg')

        import easyocr
        import cv2 as cv
        import sys
        reader = easyocr.Reader(['en'])
        import win32com.client as wincl
        speak = wincl.Dispatch("SAPI.SpVoice")
        img = cv.imread('static/upload/Test.jpg')
        result = reader.readtext(img)
        print(result)
        for detection in result:
            text = detection[1]
            print(text)

            conn = mysql.connector.connect(user='root', password='', host='localhost', database='1medicinelabledb')
            cur = conn.cursor()
            cur.execute("SELECT * FROM meditb where MediName like '%" + text + "%' ")
            data = cur.fetchone()
            if data:
                mname = data[3]
                qty = data[5]
                info = data[6]
                time = data[4]

                stext = "Medicine Name:" + mname + "Quantity:" + str(qty) + "Info" + str(info) + "Time" + str(time)
                print(stext)
                speak.Speak(stext)
                break
    return render_template('Predict.html')







def sendmsg(targetno, message):
    import requests
    requests.post(
        "http://smsserver9.creativepoint.in/api.php?username=fantasy&password=596692&to=" + targetno + "&from=FSSMSS&message=Dear user  your msg is " + message + " Sent By FSMSG FSSMSS&PEID=1501563800000030506&templateid=1507162882948811640")


def sendmsg(Mailid, message):
    import smtplib
    from email.mime.multipart import MIMEMultipart
    from email.mime.text import MIMEText
    from email.mime.base import MIMEBase
    from email import encoders

    fromaddr = "sampletest685@gmail.com"
    toaddr = Mailid

    # instance of MIMEMultipart
    msg = MIMEMultipart()

    # storing the senders email address
    msg['From'] = fromaddr

    # storing the receivers email address
    msg['To'] = toaddr

    # storing the subject
    msg['Subject'] = "Alert"

    # string to store the body of the mail
    body = message

    # attach the body with the msg instance
    msg.attach(MIMEText(body, 'plain'))

    # creates SMTP session
    s = smtplib.SMTP('smtp.gmail.com', 587)

    # start TLS for security
    s.starttls()

    # Authentication
    s.login(fromaddr, "hneucvnontsuwgpj")

    # Converts the Multipart msg into a string
    text = msg.as_string()

    # sending the mail
    s.sendmail(fromaddr, toaddr, text)

    # terminating the session


if __name__ == '__main__':
    app.run(debug=True, use_reloader=True)
