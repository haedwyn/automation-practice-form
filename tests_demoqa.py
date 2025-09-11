from selene import browser, be, have, command
from pathlib import Path

def test_full_form_smoke():
    browser.config.window_width = 1920
    browser.config.window_height = 1080
    browser.open('https://demoqa.com/automation-practice-form')

    # Имя/фамилия/почта/телефон
    browser.element('#firstName').type('Anna')
    browser.element('#lastName').type('Tester')
    browser.element('#userEmail').type('anna@test.com')
    browser.element('[for="gender-radio-1"]').click()
    browser.element('#userNumber').type('1234567890')

    # Дата рождения
    dob = browser.element('#dateOfBirthInput')
    dob.click(); dob.type('\ue009' + 'a').type('15 May 2000').press_enter()

    # Subjects
    sub = browser.element('#subjectsInput')
    sub.type('Math').press_enter()
    sub.type('Eng').press_enter()

    # Хобби
    browser.element('[for="hobbies-checkbox-1"]').click()  # Sports
    browser.element('[for="hobbies-checkbox-2"]').click()  # Reading

    # Upload
    file_path = str(Path(__file__).parent / 'testfile.txt')
    Path(file_path).write_text('demoqa upload')
    browser.element('#uploadPicture').set_value(file_path)

    # Адрес
    browser.element('#currentAddress').type('SPB, Nevsky 1')

    # State & City (react-select)
    browser.element('#state').perform(command.js.scroll_into_view).click()
    browser.element('#state input[id^="react-select"][id$="-input"]').type('NCR').press_enter()
    browser.element('#city').click()
    browser.element('#city input[id^="react-select"][id$="-input"]').type('Delhi').press_enter()

    # Submit (через js, чтобы избежать перекрытий)
    browser.element('#submit').perform(command.js.click)

    # Проверки модалки:
    modal = browser.element('.modal-content').should(be.visible)
    rows = modal.all('table tbody tr')

    # Проверяем наиболее важные поля (не все подряд, а «ключевые»)
    modal.should(have.text('Anna Tester'))
    modal.should(have.text('anna@test.com'))
    modal.should(have.text('Male'))
    modal.should(have.text('1234567890'))
    modal.should(have.text('15 May,2000'))          # demoqa форматирует с запятой
    modal.should(have.text('Maths'))
    modal.should(have.text('English'))
    modal.should(have.text('Sports'))
    modal.should(have.text('Reading'))
    modal.should(have.text('SPB, Nevsky 1'))
    modal.should(have.text('NCR Delhi'))
    modal.should(have.text('testfile.txt'))
