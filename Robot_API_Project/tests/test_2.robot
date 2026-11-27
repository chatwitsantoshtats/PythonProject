*** Settings ***
Resource    ../Resources/equipment_keywords.resource

Suite Setup    Create API Session

*** Test Cases ***
TC1_GETAll
    Log To Console    Test1 Started
    ${response}=    Get All Equipment   200
    ${data}=    Set Variable    ${response.json()}
    Should Be Equal As Integers    ${response.status_code}    200
    Length Should Be    ${data}    3

TC1_GETBYID
    Log To Console    Test2 Started
    ${response}=    Get Equipment by id     103     200
    ${data}=    Set Variable    ${response.json()}
    Should Be Equal As Integers    ${response.status_code}    200
    Should Be Equal As Integers     ${data}[id]     103