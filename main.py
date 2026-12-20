from bs4 import BeautifulSoup

with open('home.html', 'r') as html_file:
    content = html_file.read()
    # print(content)

    soup = BeautifulSoup(content, 'lxml')
    # print(soup.prettify())

    # courses_html_tags = soup.find_all('h2')
    # for course in courses_html_tags:
    #     print(course        .text)

    course_cards = soup.find_all("div",class_ = "course")

    for card in course_cards:
        # print(card.h2)

        course_name = card.h2.text
        course_price = card.a.text.split()[-1]

        # print(course_name)
        # print(course_price)

        print(f'{course_name} costs {course_price}')