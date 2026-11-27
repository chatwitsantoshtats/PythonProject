
*** Settings ***
Library    SeleniumLibrary
Test Teardown    Close All Browsers

*** Variables ***
${URL}    https://www.amazon.in/
${BROWSER}    chrome

*** Test Cases ***
Verify Login Functionality
    Open Browser    ${URL}    ${BROWSER}
    Maximize Browser Window
    Sleep   5s
    Input Text      Id=twotabsearchtextbox      iphone 18 pro max
    Sleep   5s
    Click Element       id=nav-search-submit-button
    