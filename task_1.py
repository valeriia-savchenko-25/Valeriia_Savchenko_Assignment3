book_profile = {
    "title": "The Nightingale",
    "author": "Kristin Hannah",
    "year": 2015,
    "publisher_info": {
        "name": "St. Martin's Press",
        "country": "the United States"
    }
}
book_title_author = book_profile["title"] + " " + book_profile["author"]
book_publisher = book_profile["publisher_info"]["name"]
print(book_title_author)
print(book_publisher)
print(f"Novel {book_profile['title']} by {book_profile['author']} was published in {book_profile['publisher_info']['country']}")
if book_profile["year"]:
    print(f"in {book_profile["year"]}")
else:
    print("Year of publication is unknown")