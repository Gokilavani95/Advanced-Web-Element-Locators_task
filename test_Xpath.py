from selenium import webdriver
from selenium.webdriver.common.by import By
import pytest
import time

@pytest.fixture
def setup():
    driver = webdriver.Chrome()
    driver.maximize_window()
    yield driver
    #driver.quit()


def test_LIVEClasses_XPATH_relationship(setup):
    driver = setup
    driver.get("https://www.guvi.in")
    #Parent element of LIVE Classes
    #//div[@id='solutions']//p[text()='LIVE Classes'] = LIVE CLasses
    parent_LIVEclasses = driver.find_element(By.XPATH,"//div[@id='solutions']//p[text()='LIVE Classes']/parent::div")
    time.sleep(2)
    print("Parent tag:",parent_LIVEclasses.tag_name)

    #Child element of LIVE Classes
    firstchild_Liveclass = driver.find_element(By.XPATH,"//div[@id='solutions']//p[text()='LIVE Classes']/parent::div/child::*[1]")
    time.sleep(2)
    print("First child tag:",firstchild_Liveclass.tag_name)

    child_liveclass = driver.find_elements(By.XPATH,"//div[@id='solutions']//p[text()='LIVE Classes']/parent::div/child::*")
    time.sleep(2)
    print("Total child elements:",len(child_liveclass))

    #first sibling of Live class
    sibling_liveclass = driver.find_element(By.XPATH,"//div[@id='solutions']//p[text()='LIVE Classes']/following-sibling::*[1]")
    time.sleep(2)
    print("Sibling tag:",sibling_liveclass.tag_name)

    #second sibling of live class
    siblings = driver.find_elements(
        By.XPATH, "//div[@id='solutions']//p[text()='LIVE Classes']/following-sibling::*"
    )

    if len(siblings) >= 2:
        second_sibling_liveclass = siblings[1]   
        print("Second sibling tag:", second_sibling_liveclass.tag_name)
    else:
        print("Second sibling not found")

    #ancestor of live class
    ancestor_liveclass = driver.find_element(By.XPATH,"//div[@id='solutions']//p[text()='LIVE Classes']//ancestor::*")
    time.sleep(2)
    print("Ancestor tag:",ancestor_liveclass.tag_name)

    #Preceding element of live class
    preceding_liveclass = driver.find_element(By.XPATH,"//div[@id='solutions']//p[text()='LIVE Classes']/preceding::*")
    time.sleep(2)
    print("Preceding element tag:",preceding_liveclass.tag_name)

def test_courses_XPATH_relationship(setup):
    driver = setup
    driver.get("https://www.guvi.in")
    #Parent of courses
    #//div[@id='solutions']//p[text()='Courses'] - Courses
    courses_parent = driver.find_element(By.XPATH,"//div[@id='solutions']//p[text()='Courses']/parent::div")
    time.sleep(2)
    print("Courses parent tag:",courses_parent.tag_name)
    print("Courses parent text:",courses_parent.text)

    #Child of courses
    firstchild_courses = driver.find_element(By.XPATH,"//div[@id='solutions']//p[text()='Courses']/parent::div/child::*[1]")
    time.sleep(2)
    print("First child tag:",firstchild_courses.tag_name)
    print("First child text:",firstchild_courses.text)

    #First sibling of courses
    first_sibling_courses = driver.find_element(By.XPATH,"//div[@id='solutions']//p[text()='Courses']/following-sibling::*[1]")
    time.sleep(2)
    print("First sibling of COurse",first_sibling_courses.text)
    print("First sibling of COurse tag",first_sibling_courses.tag_name)

    #second siblings of courses
    siblings_courses = driver.find_elements(
        By.XPATH,"//div[@id='solutions']//p[text()='Courses']/following-sibling::*"
        )
    if len(siblings_courses)>=2:
        second_sibling_courses = siblings_courses[1]
        print("Second sibling of COurse",second_sibling_courses.text())
    else:
        print("No sibling for courses")

    #ancestor of Courses
    ancestor_courses = driver.find_element(By.XPATH,"//div[@id='solutions']//p[text()='Courses']//ancestor::*")
    time.sleep(2)
    print("Ancestor tag of courses:",ancestor_courses.tag_name)

    #preceding element of courses
    preceding_courses = driver.find_element(By.XPATH,"//div[@id='solutions']//p[text()='Courses']/preceding::*")
    time.sleep(2)   
    print("Preceding element tag of courses:",preceding_courses.tag_name)

def test_Practice_XPATH_relationship(setup):
    driver = setup
    driver.get("https://www.guvi.in")
    #Parent of Practice
    #//div[@id='solutions']//p[text()='Practice'] - Practice element
    courses_parent = driver.find_element(By.XPATH,"//div[@id='solutions']//p[text()='Practice']/parent::div")
    time.sleep(2)
    print("Practice parent tag:",courses_parent.tag_name)
    print("Practice parent text:",courses_parent.text)

    #Child of Practice
    firstchild_Practice = driver.find_element(By.XPATH,"//div[@id='solutions']//p[text()='Practice']/parent::div/child::*[1]")
    time.sleep(2)
    print("First child tag:",firstchild_Practice.tag_name)
    print("First child text:",firstchild_Practice.text)

    #First sibling of Practice
    first_sibling_Practice = driver.find_element(By.XPATH,"//div[@id='solutions']//p[text()='Practice']/following-sibling::*[1]")
    time.sleep(2)
    print("First sibling of Practice",first_sibling_Practice.text)
    print("First sibling of Practice tag",first_sibling_Practice.tag_name)

    #second siblings of Practice
    siblings_Practice = driver.find_elements(
        By.XPATH,"//div[@id='solutions']//p[text()='Practice']/following-sibling::*"
        )
    if len(siblings_Practice)>=2:
        second_sibling_Practice = siblings_Practice[1]
        print("Second sibling of Practice",second_sibling_Practice.text)
    else:
        print("No second sibling for Practice")

    #Ancestor of Practice
    ancestor_Practice = driver.find_element(By.XPATH,"//div[@id='solutions']//p[text()='Practice']//ancestor::*")
    time.sleep(2)
    print("Ancestor tag of Practice:",ancestor_Practice.tag_name)

    #preceding element of Practice
    preceding_Practice = driver.find_element(By.XPATH,"//div[@id='solutions']//p[text()='Practice']/preceding::*")
    time.sleep(2)
    print("Preceding element tag of Practice:",preceding_Practice.tag_name)

def test_Resources_XPATH_relationship(setup):
    driver = setup
    driver.get("https://www.guvi.in")
    #Parent of Resources
    #//div[@id='solutions']//p[text()='Resources'] - Resources element
    resources_parent = driver.find_element(By.XPATH,"//div[@id='solutions']//p[text()='Resources']/parent::div")
    time.sleep(2)
    print("Resources parent tag:",resources_parent.tag_name)
    print("Resources parent text:",resources_parent.text)

    #Child of Resources
    firstchild_Resources = driver.find_element(By.XPATH,"//div[@id='solutions']//p[text()='Resources']/parent::div/child::*[1]")
    time.sleep(2)
    print("First child tag:",firstchild_Resources.tag_name)
    print("First child text:",firstchild_Resources.text)

    #First sibling of Resources
    first_sibling_Resources = driver.find_element(By.XPATH,"//div[@id='solutions']//p[text()='Resources']/following-sibling::*[1]")
    time.sleep(2)
    print("First sibling of Resources tag",first_sibling_Resources.tag_name)

    #second siblings of Resources
    siblings_Resources = driver.find_elements(
        By.XPATH,"//div[@id='solutions']//p[text()='Resources']/following-sibling::*"
        )
    if len(siblings_Resources)>=2:
        second_sibling_Resources = siblings_Resources[1]
        print("Second sibling of Resources",second_sibling_Resources.text)
    else:
        print("No second sibling for Resources")

    #Ancestor of Resources
    ancestor_Resources = driver.find_element(By.XPATH,"//div[@id='solutions']//p[text()='Resources']//ancestor::*")
    time.sleep(2)
    print("Ancestor tag of Resources:",ancestor_Resources.tag_name)

    #preceding element of Resources
    preceding_Resources = driver.find_element(By.XPATH,"//div[@id='solutions']//p[text()='Resources']/preceding::*")
    time.sleep(2)
    print("Preceding element tag of Resources:",preceding_Resources.tag_name)

def test_OurProducts_XPATH_relationship(setup):
    driver = setup
    driver.get("https://www.guvi.in")
    #Parent of Our Products
    #//div[@id='solutions']//p[text()='Our Products'] - Our Products element
    our_products_parent = driver.find_element(By.XPATH,"//div[@id='solutions']//p[text()='Our Products']/parent::div")
    time.sleep(2)
    print("Our Products parent tag:",our_products_parent.tag_name)
    print("Our Products parent text:",our_products_parent.text)

    #Child of Our Products
    firstchild_OurProducts = driver.find_element(By.XPATH,"//div[@id='solutions']//p[text()='Our Products']/parent::div/child::*[1]")
    time.sleep(2)
    print("First child tag:",firstchild_OurProducts.tag_name)
    print("First child text:",firstchild_OurProducts.text)

    #First sibling of Our Products
    first_sibling_OurProducts = driver.find_element(By.XPATH,"//div[@id='solutions']//p[text()='Our Products']/following-sibling::*[1]")
    time.sleep(2)
    print("First sibling of Our Products tag:",first_sibling_OurProducts.tag_name)

    #second siblings of Our Products
    siblings_OurProducts = driver.find_elements(
        By.XPATH,"//div[@id='solutions']//p[text()='Our Products']/following-sibling::*"
        )
    if len(siblings_OurProducts)>=2:
        second_sibling_OurProducts = siblings_OurProducts[1]
        print("Second sibling of Our Products:",second_sibling_OurProducts.text)
    else:
        print("No second sibling for Our Products")

    #Ancestor of Our Products
    ancestor_OurProducts = driver.find_element(By.XPATH,"//div[@id='solutions']//p[text()='Our Products']//ancestor::*")
    time.sleep(2)
    print("Ancestor tag of Our Products:",ancestor_OurProducts.tag_name)

    #Preceding element of Our Products
    preceding_OurProducts = driver.find_element(By.XPATH,"//div[@id='solutions']//p[text()='Our Products']/preceding::*")
    time.sleep(2)
    print("Preceding element tag of Our Products:",preceding_OurProducts.tag_name)

def test_Login_XPATH_relationship(setup):
    driver = setup
    driver.get("https://www.guvi.in")
    #Parent of Login element
    #XPATH for Login Button = //button[@id='login-btn']
    parent_LoginButton = driver.find_element(By.XPATH,"//button[@id='login-btn']/parent::*")
    print("Parent tag of Login button: ",parent_LoginButton.tag_name)
    print("Parent text of Login button: ",parent_LoginButton.text)

    #Child of Login Button
    firstchild_LoginButton = driver.find_element(By.XPATH,"//button[@id='login-btn']/parent::*/child::*[1]")
    print("First child of Login button: ",firstchild_LoginButton.text)
    print("First child tag of Login button: ",firstchild_LoginButton.tag_name)

    #First sibling of Login Button
    first_sibling_LoginButton = driver.find_element(By.XPATH,"//button[@id='login-btn']/following-sibling::*[1]")
    time.sleep(2)
    print("First sibling of Login button:",first_sibling_LoginButton.tag_name)

    #second siblings of Login Button
    siblings_LoginButton = driver.find_elements(
        By.XPATH,"//button[@id='login-btn']/following-sibling::*"
        )
    if len(siblings_LoginButton)>=2:
        second_sibling_LoginButton = siblings_LoginButton[1]
        print("Second sibling of Login button:",second_sibling_LoginButton.text)
    else:
        print("No second sibling for Login button.")

    #Ancestor of Login Button
    ancestor_LoginButton = driver.find_element(By.XPATH,"//button[@id='login-btn']//ancestor::*")
    time.sleep(2)
    print("Ancestor tag of Login button:",ancestor_LoginButton.tag_name)

    #Preceding element of Login Button
    preceding_LoginButton = driver.find_element(By.XPATH,"//button[@id='login-btn']/preceding::*")
    time.sleep(2)
    print("Preceding element tag of Login button:",preceding_LoginButton.tag_name)

    #Parent of signup element
    #XPATH for signup Button = //button[text()='Sign Up']
    parent_SignupButton = driver.find_element(By.XPATH,"//button[text()='Sign up']/parent::*")
    print("Parent tag of Signup button: ",parent_SignupButton.tag_name)

    #Firstchild element
    firstchild_signup = driver.find_element(By.XPATH,"//button[text()='Sign up']/parent::*/child::*[1]")
    print("First child of Signup button: ",firstchild_signup.text)
    print("First child tag of Signup button: ",firstchild_signup.tag_name)

    #Ancestor of Signup Button
    ancestor_SignupButton = driver.find_element(By.XPATH,"//button[text()='Sign up']//ancestor::*")
    time.sleep(2)
    print("Ancestor tag of Signup button:",ancestor_SignupButton.tag_name)

    #Preceding element of Signup Button
    preceding_SignupButton = driver.find_element(By.XPATH,"//button[text()='Sign up']/preceding::*")
    time.sleep(2)
    print("Preceding element tag of Signup button:",preceding_SignupButton.tag_name)

def test_href_parent_elements(setup):
    driver = setup
    driver.get("https://www.guvi.in")
    #href parent elements
    parentelemeent_href = driver.find_elements(By.XPATH,"//a[@href]/parent::*")
    print("Total parent elements of href tag: ",len(parentelemeent_href))

