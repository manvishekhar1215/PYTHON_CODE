import re 
def filter_emails(lst):
    pattern=r"^[A-Za-z0-9][A-Za-z0-9._]*@[A-Za-z]+\.[A-Za-z]{2,4}$"
    return [email for email in lst if re.match(pattern,email)]
email=["test@example.com","invalid.email","valid@test.com"]
print(filter_emails(email))