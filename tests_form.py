from selene import browser, be, have, command

def test_select_state_city():
    browser.config.window_width = 1920
    browser.config.window_height = 1080

    browser.open('https://demoqa.com/automation-practice-form')

    # базовые поля
    browser.element('#firstName').should(be.blank).type('Anna')
    browser.element('#lastName').should(be.blank).type('Tester')
    browser.element('[for="gender-radio-1"]').click()
    browser.element('#gender-radio-1').should(be.selected)
    browser.element('#userNumber').should(be.blank).type('1234567890')

    # --- State: NCR ---
    browser.element('#state').perform(command.js.scroll_into_view).click()
    browser.element('#state input[id^="react-select"][id$="-input"]').type('NCR').press_enter()

    # --- City: Delhi ---
    browser.element('#city').click()
    browser.element('#city input[id^="react-select"][id$="-input"]').type('Delhi').press_enter()

    # Submit + проверка модалки
    browser.element('#submit').click()
    browser.element('.modal-content').should(be.visible)