from django.shortcuts import render
from django.template import RequestContext
from django.contrib import messages
from django.http import HttpResponse
from django.conf import settings
import os
import io
import base64
import matplotlib.pyplot as plt
import pymysql
import pandas as pd
import numpy as np
from sklearn.feature_extraction.text import CountVectorizer
from sklearn.metrics.pairwise import cosine_similarity
import seaborn as sns

global dataset
dataset = None

def get_dataset():
    global dataset
    if dataset is None:
        dataset = pd.read_csv("Dataset/Dataset.csv")
    return dataset

def SuggestionAction(request):
    if request.method == 'POST':
        pname = request.POST.get('t1', False)
        if not pname:
            context = {'data': '<font color="red">Please enter a purchasing product category.</font>'}
            return render(request, 'UserScreen.html', context)
        
        df_local = get_dataset().copy()
        df_local['Product_Category_Preference'] = df_local['Product_Category_Preference'].str.lower()
        
        # Verify the user input category is in the dataset (case-insensitive check)
        input_book = pname.strip().lower()
        available_categories = df_local['Product_Category_Preference'].unique()
        if input_book not in available_categories:
            output = '<font color="red">Invalid product category. Available categories are: ' + ", ".join(available_categories) + "</font>"
            context = {'data': output}
            return render(request, 'UserScreen.html', context)
            
        df_local = df_local.drop_duplicates(subset='Product_Category_Preference')
        vectorizer = CountVectorizer()
        vectorized = vectorizer.fit_transform(df_local['Product_Category_Preference'])
        similarities = cosine_similarity(vectorized)
        df = pd.DataFrame(similarities, columns=df_local['Product_Category_Preference'], index=df_local['Product_Category_Preference']).reset_index()
        
        df[input_book] = pd.to_numeric(df[input_book])
        recommendations = pd.DataFrame(df.nlargest(11, input_book)['Product_Category_Preference'])
        recommendations = recommendations[recommendations['Product_Category_Preference'] != input_book]
        columns = ['Product Suggestion']
        output = '<table border=1 align=center width=100%><tr>'
        for i in range(len(columns)):
            output += '<th><font size="3" color="black">' + columns[i] + '</th>'
        output += '</tr>'
        recommendations = recommendations.values
        for i in range(len(recommendations)):
            output += '<tr><td><font size="3" color="black">' + str(recommendations[i, 0]) + '</td>'
            output += '</tr>'
        output += "</table></br></br></br></br>"
        context = {'data': output}
        return render(request, 'UserScreen.html', context)

def Suggestion(request):
    if request.method == 'GET':
        return render(request, 'Suggestion.html', {})

def Visualization(request):
    if request.method == 'GET':
        return render(request, 'Visualization.html', {})

def VisualizationAction(request):
    if request.method == 'POST':
        age_str = request.POST.get('t1', False)
        try:
            age = int(age_str)
        except (ValueError, TypeError):
            age = 0
            
        df_local = get_dataset().copy()
        dataset1 = df_local.loc[df_local['Age'] >= age]
        
        if dataset1.empty:
            context = {'data': "No customer records found for age >= " + str(age)}
            return render(request, 'UserScreen.html', context)
            
        figure, axis = plt.subplots(nrows=2, ncols=2, figsize=(15, 10))
        axis[0, 0].set_title("Top Purchase Items Customer Wise")
        axis[0, 1].set_title("Gender Wise Product Purchase Graph")
        
        data = dataset1.groupby(["Product_Category_Preference"])['Purchase_Frequency'].sum().sort_values(ascending=False).reset_index(name='Purchase Count').reset_index()
        sns.lineplot(data=data, x="Product_Category_Preference", y="Purchase Count", ax=axis[0, 0])
        
        data = dataset1.groupby(['Product_Category_Preference', 'Gender']).size().reset_index()
        data = data.rename(columns={0: 'Count'})
        sns.barplot(x='Product_Category_Preference', y='Count', hue='Gender', data=data, ax=axis[0, 1])
        
        axis[1, 0].set_title("Customers % from Different Locations")
        axis[1, 1].set_title("Distribution of Total Spending Graph")
        
        dataset1.groupby("Location").size().plot.pie(autopct='%.0f%%', ax=axis[1, 0])
        sns.distplot(dataset1['Total_Spending'], bins=15, ax=axis[1, 1])
        
        buf = io.BytesIO()
        plt.savefig(buf, format='png', bbox_inches='tight')
        plt.close(figure)
        img_b64 = base64.b64encode(buf.getvalue()).decode()
        plt.clf()
        plt.cla()
        context = {'data': "Customer Behaviour Visualization", 'img': img_b64}
        return render(request, 'UserScreen.html', context)

def LoadDataset(request):    
    if request.method == 'GET':
        df_local = get_dataset()
        columns = df_local.columns
        data = df_local.values
        output = '<table border=1 align=center width=100%><tr>'
        for i in range(len(columns)):
            output += '<th><font size="3" color="black">' + columns[i] + '</th>'
        output += '</tr>'
        for i in range(len(data)):
            output += '<tr>'
            for j in range(len(data[i])):
                output += '<td><font size="3" color="black">' + str(data[i, j]) + '</td>'
            output += '</tr>'
        output += "</table></br></br></br></br>"
        context = {'data': output}
        return render(request, 'UserScreen.html', context)

def UserLoginAction(request):
    if request.method == 'POST':
        status = "none"
        users = request.POST.get('t1', False)
        password = request.POST.get('t2', False)
        
        try:
            con = pymysql.connect(host='127.0.0.1', port=3306, user='root', password='root', database='behaviour', charset='utf8')
            with con:
                cur = con.cursor()
                cur.execute("SELECT username, password FROM register WHERE username = %s", (users,))
                row = cur.fetchone()
                if row and row[1] == password:
                    status = "success"
        except Exception as e:
            context = {'data': 'Database connection failed: ' + str(e) + '. Please ensure MySQL is running.'}
            return render(request, 'UserLogin.html', context)
            
        if status == 'success':
            request.session['username'] = users
            context = {'data': 'Welcome ' + users}
            return render(request, "UserScreen.html", context)
        else:
            context = {'data': 'Invalid username or password'}
            return render(request, 'UserLogin.html', context)

def SignupAction(request):
    if request.method == 'POST':
        username = request.POST.get('t1', False)
        password = request.POST.get('t2', False)
        contact = request.POST.get('t3', False)
        email = request.POST.get('t4', False)
        address = request.POST.get('t5', False)
               
        output = "none"
        try:
            con = pymysql.connect(host='127.0.0.1', port=3306, user='root', password='root', database='behaviour', charset='utf8')
            with con:
                cur = con.cursor()
                cur.execute("SELECT username FROM register WHERE username = %s", (username,))
                row = cur.fetchone()
                if row:
                    output = username + " Username already exists"
        except Exception as e:
            context = {'data': 'Database connection failed: ' + str(e) + '. Please ensure MySQL is running.'}
            return render(request, 'Signup.html', context)
            
        if output == "none":
            try:
                db_connection = pymysql.connect(host='127.0.0.1', port=3306, user='root', password='root', database='behaviour', charset='utf8')
                with db_connection:
                    db_cursor = db_connection.cursor()
                    student_sql_query = "INSERT INTO register VALUES(%s, %s, %s, %s, %s)"
                    db_cursor.execute(student_sql_query, (username, password, contact, email, address))
                    db_connection.commit()
                    if db_cursor.rowcount == 1:
                        output = "Signup process completed. Login to perform Customer Behaviour Analysis"
            except Exception as e:
                output = 'Signup failed: database error - ' + str(e)
                
        context = {'data': output}
        return render(request, 'Signup.html', context)       

def UserLogin(request):
    if request.method == 'GET':
        return render(request, 'UserLogin.html', {})

def AdminLogin(request):
    if request.method == 'GET':
        return render(request, 'AdminLogin.html', {})    

def index(request):
    if request.method == 'GET':
        return render(request, 'index.html', {})

def Signup(request):
    if request.method == 'GET':
        return render(request, 'Signup.html', {})

def AdminLoginAction(request):
    if request.method == 'POST':
        users = request.POST.get('t1', False)
        password = request.POST.get('t2', False)
        if users == 'admin' and password == "admin":
            request.session['username'] = users
            context = {'data': 'Welcome ' + users}
            return render(request, "AdminScreen.html", context)
        else:
            context = {'data': 'Invalid username or password'}
            return render(request, 'AdminLogin.html', context)
    
def ViewUsers(request):
    if request.method == 'GET':
        cols = ['Username', 'Password', 'Contact No', 'Email ID', 'Address']
        output = '<table border="1" align="center" width="100%"><tr>'
        font = '<font size="" color="black">'
        for i in range(len(cols)):
            output += "<td>" + font + cols[i] + "</font></td>"
        output += "</tr>"
        
        try:
            con = pymysql.connect(host='127.0.0.1', port=3306, user='root', password='root', database='behaviour', charset='utf8')
            with con:
                cur = con.cursor()
                cur.execute("SELECT * FROM register")
                rows = cur.fetchall()
                for row in rows:
                    output += "<tr><td>" + font + str(row[0]) + "</font></td>"
                    output += "<td>" + font + str(row[1]) + "</font></td>"
                    output += "<td>" + font + str(row[2]) + "</font></td>"
                    output += "<td>" + font + str(row[3]) + "</font></td><td>" + font + str(row[4]) + "</font></td></tr>"     
            output += "</table><br/><br/><br/><br/>"    
        except Exception as e:
            output = 'Database connection failed: ' + str(e) + '. Please ensure MySQL is running.'
            
        context = {'data': output}
        return render(request, "AdminScreen.html", context)

