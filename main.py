def test_login(username, password):
    if username == "admin" and password == "1234":
        print ("successful")
    else:
        print ("failed")
test_login("admin","1234")
test_login("user", "0000")
