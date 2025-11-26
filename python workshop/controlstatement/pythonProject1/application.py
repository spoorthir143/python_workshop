class Application:

    def __init__(self,application_name,category,company,app_size,no_of_users,ratings):
        self.application_name=application_name
        self.category=category
        self.company=company
        self.app_size=app_size
        self.no_of_users=no_of_users
        self.ratings=ratings

    def signup(self):
        print(f"signup done {self.application_name}")

    def login(self):
        print(f"welcome to {self.application_name}")

    def logout(self):
        print(f"thank you for using {self.application_name}")

app1=Application("instagram","social media","meta","55","20000","4.9")
app2=Application("facebook","social media","meta","43","3000","4.7")
app3=Application("amazon","shopping","amazon","65","4000","4.6")








app1.sigup()
app1.login()
app1.logout()

