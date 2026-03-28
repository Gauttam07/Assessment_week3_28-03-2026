*** Settings ***
Documentation  Task1
Library    SeleniumLibrary

*** Variables ***
${url}    https://www.myntra.com/
${browswer}  chrome
*** Test Cases ***
Myntra Filter Test Task
    Open Browser    ${url}  ${browswer}
    Maximize Browser Window
    Sleep    2s

    Mouse Over    xpath=//a[text()='Women']
    Sleep    2s

    Click Element    xpath=//a[text()="Lehenga Cholis"]
    Sleep    3s

    Scroll Element Into View    (//div[@class="vertical-filters-filters"])[2]
    Sleep    2s

    Click Element    xpath=//label[contains(.,'Blue')]
    Sleep    2s

    ${product}=    Get Text    (//h3[@class='product-brand'])[1]

    Log To Console    Product Name: ${product}

    Close Browser