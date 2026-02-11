# ========= SHIV SHUTTERING =========
# 1. Daily Labour Entry
# 2. Chowk Labour Entry
# 3. Daily Expenses Entry
# 4. Payment Received
# 5. View Reports
# 6. Exit
# Enter your choice:


import mysql.connector

con = mysql.connector.connect(
host="localhost",
user="root",
password="your_password",
database="shivshuttering"
)

cursor = con.cursor() 

def daily_labour_entry():
   # Enter Date (DD-MM-YYYY):
    # Enter Labour ID:
    # Enter Labour Name:
    # Enter Attendance (1 = Full, 0.5 = Half):
    # Enter Daily Amount:
    # Enter Given Amount (0 if not paid):
    # Enter Site Name:
    # Save entry? (y/n):
    from datetime import datetime
    def get_date():
        s=input ("Enter date (DD-MM-YYYY): ")
        d=datetime.strptime(s, "%d-%m-%Y").date ()
        return d
        
    def labour_id():
        l_id=int(input("Enter labour id : "))
        return l_id  
    def labour_name():
        l_name=input("Enter name of labour : ") 
        return l_name
    def attendance():
        n=int(input("Press 1 for 1,2 for 1.5 ,3 for 2,4 for 0.5,5 for 0 : "))
        if n==1:
            att=1
            a=float(att)
            return a
        elif n==2:
            att=1.5
            a=float(att)
            return a  
        elif n==3:
            att=2
            a=float(att)
            return a      
        elif n==4:
            att=0.5
            a=float(att)
            return a     
        elif n==5:
            att=0
            a=float(att)
            return a      
        else:
            return "Invalid input"  
    def daily_amount(att):
        rate=float(input("Enter rate : "))
        d_amt=rate*att
        return d_amt
    def given_amount(d_amt):
        g_amt=float(input("Enter Given Amount (0 if not paid):"))
        print("Daily Amount : ",d_amt)
        return g_amt
    def balance(d_amt,g_amt):   
        x=d_amt-g_amt
        # if g_amt>d_amt:
        #     return 
        return x
    def site():
        si=input("Enter site data : ")
        return si
    def get_data(d,l_id,l_name,a,d_amt,g_amt,x,si):
        print("Date : ",d)
        print("Labour id : ",l_id) 
        print("Labour name : ",l_name)
        print("Attendance : ",a)
        print("Daily Amount : ",d_amt)
        print("Given amount : ",g_amt)
        print("Balance for given date : ",x)
        print("Site : ",si)
    def insertion(d,l_id,l_name,a,d_amt,g_amt,si):
        import mysql.connector

        con = mysql.connector.connect(
            host="localhost",
            user="root",
            password="Jaat@2010",
            database="shivshuttering"
        )

        cursor = con.cursor() 

        sql = '''
        INSERT INTO daily_labour
        (work_date, labour_id, name, attendance, daily_amount, given_amount, site)
        VALUES (%s, %s, %s, %s, %s, %s, %s)
        '''
        values = (d, l_id, l_name, a, d_amt, g_amt, si)

        cursor.execute(sql, values)
        con.commit()
        print("Data inserted")  
        con.close()

    


    d=get_date()
    l_id=labour_id()
    l_name=labour_name()
    att=attendance()
    d_amt=daily_amount(att)
    g_amt=given_amount(d_amt)
    x=balance(d_amt,g_amt)
    si=site()
    # get_data(d,l_id,l_name,att,d_amt,g_amt,x,si)
    k=input("Press 'y' to save entry and 'n' to don't save :  ")
    if k=='y':
        insertion(d,l_id,l_name,att,d_amt,g_amt,si)
    elif k=='n':
        print("Data insertion discarded")    
    else:
        print("Invalid input")    

def chowk_labour():
# Enter Date (DD-MM-YYYY):
# Enter Number of People:
# Enter Contractor Name:
# Enter Attendance:
# Enter Rate Amount:
# Enter Given Amount:
# Enter Site Name:
# Save entry? (y/n):
    from datetime import datetime
    def get_date():
        s=input ("Enter date (DD-MM-YYYY): ")
        d=datetime.strptime(s, "%d-%m-%Y").date ()
        return d
    def n_people():
        n=int(input("Enter number of people : "))
        return n
    def  c_name():
        name=input("Enter name of contractor : ")
        return name

    def attendance():
        n=int(input("Press 1 for 1,2 for 1.5 ,3 for 2,4 for 0.5,5 for 0 : "))
        if n==1:
            att=1
            a=float(att)
            return a
        elif n==2:
            att=1.5
            a=float(att)
            return a  
        elif n==3:
            att=2
            a=float(att)
            return a      
        elif n==4:
            att=0.5
            a=float(att)
            return a     
        elif n==5:
            att=0
            a=float(att)
            return a      
        else:
            return "Invalid input"  
    def daily_amount(att):
        rate=float(input("Enter rate : "))
        d_amt=rate*att
        return d_amt
    def given_amount(d_amt):
        g_amt=float(input("Enter Given Amount (0 if not paid):"))
        # print("Daily Amount : ",d_amt)
        return g_amt
    def balance(d_amt,g_amt):   
        x=d_amt-g_amt
        return x
    def site():
        si=input("Enter site data : ")
        return si
    def insertion(d,n,name,a,d_amt,g_amt,si):
        import mysql.connector

        con = mysql.connector.connect(
        host="localhost",
        user="root",
        password="Jaat@2010",
        database="shivshuttering"
        )

        cursor = con.cursor() 

        sql='''insert into  chowk_labour 
        (chowk_date,people_count,contractor_name,attendance,rate_amount,given_amount,site)
        values(%s,%s,%s,%s,%s,%s,%s)'''
        values=(d,n,name,a,d_amt,g_amt,si)
        cursor.execute(sql,values)
        con.commit()
        print("Data inserted")  
        con.close()        
    def get_data(d,n,name,a,d_amt,g_amt,x,si):
        print("Date : ",d)
        print("Number of People: ",n) 
        print("Labour name : ",name)
        print("Attendance : ",a)
        print("Daily Amount : ",d_amt)
        print("Given amount : ",g_amt)
        print("Balance for given date : ",x)
        print("Site : ",si)

    d=get_date()
    n=n_people()
    name=c_name()
    a=attendance()
    d_amt=daily_amount(a)
    g_amt=given_amount(d_amt)
    x=balance(d_amt,g_amt)
    si=site()
    k=input("Press 'y' to save entry and 'n' to don't save :  ")
    if k=='y':
        insertion(d,n,name,a,d_amt,g_amt,si)
    elif k=='n':
        print("Data insertion discarded")    
    else:
        print("Invalid input")    


def daily_expenses():
# Enter Date (DD-MM-YYYY):
# Enter Expense Name (Diesel / Tea / Oil / Food):
# Enter Expense Amount:
# Is this Oil/Food expense? (y/n):
# Enter Site Name:
# Save entry? (y/n):
    # Enter Date (DD-MM-YYYY):
# Enter Party Name:
# Enter Amount Received:
# Enter Site Name:
# Save entry? (y/n):

    from datetime import datetime
    def get_date():
        s=input ("Enter date (DD-MM-YYYY): ")
        d=datetime.strptime(s, "%d-%m-%Y").date ()
        return d
    def party_name():
        n=input("Enter name of party : ")
        return n
    def amt_rec():
        am = float(input("Enter Amount Received : "))
        return am
    def site():
        s=input("Enter site name : ")
        return s
    def bill():
        g=float(input("Enter total bill :  "))
        return g
    # def get_data(d,n,am,s):
    #     print("Date : ",d)
    #     print("Party name : ",n)
    #     print("Amount received : ",am)
    #     print("Site : ",s)
    def insertion(d,n,am,s,g):
        import mysql.connector

        con = mysql.connector.connect(
        host="localhost",
        user="root",
        password="Jaat@2010",
        database="shivshuttering"
        )

        cursor = con.cursor() 

        sql='''insert into payment 
        (payment_date,money_amount,money_party,site,bill)
        values(%s,%s,%s,%s,%s)'''
        values=(d,am,n,s,g)
        cursor.execute(sql,values)
        con.commit()
        print("Data inserted")  
        con.close()     
    d=get_date()
    n=party_name()
    am=amt_rec()
    s=site()
    g=bill()
    k=input("Press 'y' to save entry and 'n' to don't save :  ")
    if k=='y':
        insertion(d,n,am,s,g)
    elif k=='n':
        print("Data insertion discarded")    
    else:
        print("Invalid input")

def payment():
    # Enter Date (DD-MM-YYYY):
# Enter Party Name:
# Enter Amount Received:
# Enter Site Name:
# Save entry? (y/n):

    from datetime import datetime
    def get_date():
        s=input ("Enter date (DD-MM-YYYY): ")
        d=datetime.strptime(s, "%d-%m-%Y").date ()
        return d
    def party_name():
        n=input("Enter name of party : ")
        return n
    def amt_rec():
        am = float(input("Enter Amount Received : "))
        return am
    def site():
        s=input("Enter site name : ")
        return s
    def bill():
      g=float(input("Enter total bill :  "))
      return g
    # def get_data(d,n,am,s):
    #     print("Date : ",d)
    #     print("Party name : ",n)
    #     print("Amount received : ",am)
    #     print("Site : ",s)
    def insertion(d,n,am,s,g):
        import mysql.connector

        con = mysql.connector.connect(
        host="localhost",
        user="root",
        password="Jaat@2010",
        database="shivshuttering"
        )

        cursor = con.cursor() 

        sql='''insert into payment 
        (payment_date,money_amount,money_party,site,bill)
        values(%s,%s,%s,%s,%s)'''
        values=(d,am,n,s,g)
        cursor.execute(sql,values)
        con.commit()
        print("Data inserted")  
        con.close()     
    d=get_date()
    n=party_name()
    am=amt_rec()
    s=site()
    g=bill()
    k=input("Press 'y' to save entry and 'n' to don't save :  ")
    if k=='y':
        insertion(d,n,am,s,g)
    elif k=='n':
        print("Data insertion discarded")    
    else:
        print("Invalid input")    

def  view_reports():
    
    # Daily Summary
    def daily_summary():
        date = input("Enter date (YYYY-MM-DD): ")

        q = '''
        SELECT 
            IFNULL(SUM(d.daily_amount), 0) AS total_labour_amount,
            IFNULL(SUM(e.expenses_amount + e.oil_food), 0) AS total_expenses
        FROM daily_labour d
        LEFT JOIN daily_expenses e 
            ON d.work_date = e.expense_date
        WHERE d.work_date = %s;
        '''

        cursor.execute(q, (date,))
        result = cursor.fetchone()

        total_labour = result[0]
        total_expenses = result[1]
        balance = total_labour - total_expenses

        # TXT file
        filename = f"daily_summary_{date}.txt"
        with open(filename, "w") as f:
            f.write("--- DAILY SUMMARY ---\n\n")
            f.write(f"Date           : {date}\n")
            f.write(f"Total Labour   : {total_labour}\n")
            f.write(f"Total Expenses : {total_expenses}\n")
            f.write(f"Balance        : {balance}\n")

        # Screen output
        print("\n--- DAILY SUMMARY ---")
        print("Date           :", date)
        print("Total Labour   :", total_labour)
        print("Total Expenses :", total_expenses)
        print("Balance        :", balance)

        print(f"\nFile saved as: {filename}")


    # Monthly Labour Report
    def monthly_labour_report():
        month = int(input("Enter month (MM): "))
        year = int(input("Enter year (YYYY): "))
        labour = input("Enter Labour ID or Labour Name: ")

        # ID ya Name check
        if labour.isdigit():
            condition = "labour_id = %s"
            value = int(labour)
        else:
            condition = "name = %s"
            value = labour

        q = f'''
        SELECT 
            name,
            SUM(daily_amount) AS total_amount,
            SUM(given_amount) AS total_given
        FROM daily_labour
        WHERE MONTH(work_date) = %s
        AND YEAR(work_date) = %s
        AND {condition}
        GROUP BY name;
        '''

        cursor.execute(q, (month, year, value))
        row = cursor.fetchone()

        if not row:
            print("No data found")
            return

        name, total_amt, total_given = row
        balance = (total_amt or 0) - (total_given or 0)

        filename = f"monthly_labour_report_{labour}_{month}_{year}.txt"

        with open(filename, "w") as f:
            f.write(f"--- MONTHLY LABOUR REPORT ({month}-{year}) ---\n\n")
            f.write(f"Labour Name  : {name}\n")
            f.write(f"Total Amount : {total_amt}\n")
            f.write(f"Total Given  : {total_given}\n")
            f.write(f"Balance      : {balance}\n")

        print("\n--- MONTHLY LABOUR REPORT ---")
        print("Labour Name  :", name)
        print("Total Amount :", total_amt)
        print("Total Given  :", total_given)
        print("Balance      :", balance)

        print(f"\nReport saved as: {filename}")

    # Monthly Expenses
    def monthly_expenses():
        month = int(input("Enter month (MM): "))
        year = int(input("Enter year (YYYY): "))

        q = '''
        SELECT 
            daily_expenses_name,
            SUM(expenses_amount) AS total_expense,
            SUM(oil_food) AS total_oil_food
        FROM daily_expenses
        WHERE MONTH(expense_date) = %s
        AND YEAR(expense_date) = %s
        GROUP BY daily_expenses_name;
        '''

        cursor.execute(q, (month, year))
        rows = cursor.fetchall()

        filename = f"monthly_expenses_{month}_{year}.txt"

        with open(filename, "w") as f:
            f.write(f"--- MONTHLY EXPENSES REPORT ({month}-{year}) ---\n\n")

            for r in rows:
                name, expense, oil_food = r
                total = (expense or 0) + (oil_food or 0)

                output = (
                    f"Expense Name : {name}\n"
                    f"Expense Amt  : {expense}\n"
                    f"Oil/Food Amt : {oil_food}\n"
                    f"Total        : {total}\n"
                    "-----------------------------\n"
                )

                # screen pe
                print(output)

                # file me
                f.write(output)

        print(f"\nReport saved in file: {filename}")

    # Chowk Labour Monthly Report
    def chowk_labour():
        month = int(input("Enter month (1-12): "))
        year = int(input("Enter year (YYYY): "))

        q = '''
        SELECT 
            contractor_name,
            site,
            SUM(rate_amount * people_count * attendance) AS total_amount,
            SUM(given_amount) AS total_given
        FROM chowk_labour
        WHERE MONTH(chowk_date) = %s
        AND YEAR(chowk_date) = %s
        GROUP BY contractor_name, site;
        '''

        cursor.execute(q, (month, year))
        rows = cursor.fetchall()

        # 🔹 file name
        filename = f"chowk_labour_summary_{month}_{year}.txt"

        with open(filename+".txt", "w") as f:
            f.write(f"--- CHOWK LABOUR SUMMARY ({month}-{year}) ---\n\n")

            for r in rows:
                contractor, site, total_amt, total_given = r
                balance = (total_amt or 0) - (total_given or 0)

                output = (
                    f"Contractor : {contractor}\n"
                    f"Site       : {site}\n"
                    f"Total Amt  : {total_amt}\n"
                    f"Given Amt  : {total_given}\n"
                    f"Balance    : {balance}\n"
                    "-----------------------------\n"
                )

                # console me print
                print(output)

                # file me write
                f.write(output)

        print(f"\nReport saved in file: {filename}")

   
    def site_summary():
        site_name = input("Enter site name: ")

        # 1️⃣ Total Bill
        cursor.execute(
            "SELECT SUM(bill) FROM payment WHERE site=%s",
            (site_name,)
        )
        total_bill = cursor.fetchone()[0] or 0

        # 2️⃣ Total Received
        cursor.execute(
            "SELECT SUM(money_amount) FROM payment WHERE site=%s",
            (site_name,)
        )
        total_received = cursor.fetchone()[0] or 0

        balance = total_bill - total_received

        # 3️⃣ Date-wise received money
        cursor.execute(
            """
            SELECT payment_date, SUM(money_amount)
            FROM payment
            WHERE site=%s
            GROUP BY payment_date
            ORDER BY payment_date
            """,
            (site_name,)
        )

        date_wise = cursor.fetchall()

        # 4️⃣ Write to TXT file
        file=site_name
        with open(file+".txt", "w") as f:
            f.write("--- SITE SUMMARY ---\n")
            f.write(f"Site           : {site_name}\n")
            f.write(f"Total Bill     : {total_bill}\n")
            f.write(f"Total Received : {total_received}\n")
            f.write(f"Balance        : {balance}\n\n")

            f.write("--- DATE WISE RECEIVED ---\n")
            for d, amt in date_wise:
                f.write(f"{d} : {amt}\n")

        print("✅ Summary saved in "+file+".txt")

        con.close()


    c = int(input('''
    Press
    1 for Daily Summary
    2 for Monthly Labour Report
    3 for Monthly Expenses
    4 for Chowk Labour monthly Report
    5 for Site-wise Balance
            
    Your choice :
    '''))

    if c == 1:
        daily_summary()
    elif c == 2:
        monthly_labour_report()
    elif c == 3:
        monthly_expenses()
    elif c == 4:
        chowk_labour()
    elif     c==5:
        site_summary()
    else:
        print("Invalid input")

    con.close()



        
while True:
    choice = int(input("""
1. Daily Labour Entry
2. Chowk Labour Entry
3. Daily Expenses Entry
4. Payment Received
5. View Reports
6. Exit
Enter your choice: """))

    if choice == 1:
        daily_labour_entry()
    elif choice == 2:
        chowk_labour()
    elif choice == 3:
        daily_expenses()
    elif choice == 4:
        payment()
    elif choice == 5:
        view_reports()
    elif choice == 6:
        print("Thank you 🙏")
        break
    else:
        print("Invalid choice")
   
con.close()    
