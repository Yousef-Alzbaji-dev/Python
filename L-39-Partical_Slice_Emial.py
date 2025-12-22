# ------------------------------------------
# --- Practical Slice Email ---
# ------------------------------------------

theName = input("What's Your name? ").strip().capitalize()
theEmail = input("What's Your Email? ").strip().lower()

theUserName = theEmail[:theEmail.index("@")]
theWebsite = theEmail[theEmail.index("@") +1 :]
print(f"Your name is {theName} and Your email is {theEmail}")
print(f"Your user name is {theUserName} \nYour Website is {theWebsite}")