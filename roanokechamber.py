import csv
from pprint import pprint

import requests
from scrapy.selector import Selector


class Roanokechamber:
    count = 0
    file_path = "Dataset.csv"
    headers = {
        "Upgrade-Insecure-Requests": "1",
        "User-Agent": (
            "Mozilla/5.0 (Windows NT 10.0; Win64; x64) "
            "AppleWebKit/537.36 (KHTML, like Gecko) "
            "Chrome/125.0.0.0 Safari/537.36"
        ),
        "sec-ch-ua": '"Google Chrome";v="125", "Chromium";v="125", "Not.A/Brand";v="24"',
        "sec-ch-ua-mobile": "?0",
        "sec-ch-ua-platform": '"Windows"',
    }

    def target_url(self, ul):
        response = requests.get(url=ul, headers=self.headers)
        self.all_links(response)

    def all_links(self, response):
        resp = Selector(text=response.content)
        total_alphabets = resp.xpath(
            "//div[@class='btn-toolbar gz-btngroup-toolbar']/div/a/@href"
        ).getall()
        for alpha in total_alphabets:
            self.run_main(alpha)

    def run_main(self, url):
        response = requests.get(url=url, headers=self.headers)
        resp = Selector(text=response.content)

        total_companies = resp.xpath("//div[@class='card-header']/a/@href").getall()
        for company in total_companies:
            print()
            print("Currently Scraping company: ", company)
            print()
            self.scrap(company)

    def scrap(self, url):
        response = requests.get(url=url, headers=self.headers)
        resp = Selector(text=response.content)

        business_name = resp.xpath(
            "normalize-space(//h1[@itemprop='name']/text())"
        ).extract_first()
        category = resp.xpath(
            "//h5[contains(text(),'Categories')]/following-sibling::p[1]/span/text()"
        ).getall()
        category_string = " ".join(" ".join(category).split()).replace("[", "").replace("]", "")

        street_address = resp.xpath(
            "normalize-space(//span[@itemprop='streetAddress']/text())"
        ).extract_first()
        city = resp.xpath(
            "normalize-space(//span[@itemprop='addressLocality']/text())"
        ).extract_first()
        state = resp.xpath(
            "normalize-space(//span[@itemprop='addressRegion']/text())"
        ).extract_first()
        zip_code = resp.xpath(
            "normalize-space(//span[@itemprop='postalCode']/text())"
        ).extract_first()
        phone = resp.xpath(
            "normalize-space(//span[@itemprop='telephone']/text())"
        ).extract_first()
        fax = resp.xpath(
            "normalize-space(//span[@itemprop='faxNumber']/text())"
        ).extract_first()
        phone_list = resp.xpath(
            "//a[@class='card-link' and contains(@href,'tel')]/@href"
        ).getall()
        email = resp.xpath(
            "normalize-space(//span[@itemprop='email']/text())"
        ).extract_first()
        website = resp.xpath(
            "normalize-space(//a[@itemprop='url']/@href)"
        ).extract_first()

        about_section = resp.xpath(
            "//h3[contains(text(),'About Us')]/following-sibling::p/text()"
        ).getall()
        about_section_string = (
            " ".join(" ".join(about_section).split()).replace("[", "").replace("]", "")
        )

        facebook = resp.xpath(
            "normalize-space(//a[@title='View on Facebook']/@href)"
        ).extract_first()
        twitter = resp.xpath(
            "normalize-space(//a[@title='View on Twitter']/@href)"
        ).extract_first()
        linkedin = resp.xpath(
            "normalize-space(//a[@title='View on LinkedIn']/@href)"
        ).extract_first()
        all_social_media_list = resp.xpath(
            "//li[@class='list-group-item gz-card-social']/a/@href"
        ).getall()

        hours = resp.xpath(
            "//strong[contains(text(),'Hours:')]/parent::p/following-sibling::p[1]/text()"
        ).getall()
        hours_string = " ".join(" ".join(hours).split()).replace("[", "").replace("]", "")

        contact_name_1 = resp.xpath(
            "normalize-space((//div[@class='card gz-rep-card'])[1]//div[@class='gz-member-repname ']/text())"
        ).extract_first()
        title_1 = resp.xpath(
            "normalize-space((//div[@class='card gz-rep-card'])[1]//div[@class='gz-member-reptitle']/text())"
        ).extract_first()
        phone_1 = resp.xpath(
            "normalize-space((//div[@class='card gz-rep-card'])[1]//span[@class='gz-rep-phone-num']/text())"
        ).extract_first()

        contact_name_2 = resp.xpath(
            "normalize-space((//div[@class='card gz-rep-card'])[2]//div[@class='gz-member-repname ']/text())"
        ).extract_first()
        title_2 = resp.xpath(
            "normalize-space((//div[@class='card gz-rep-card'])[2]//div[@class='gz-member-reptitle']/text())"
        ).extract_first()
        phone_2 = resp.xpath(
            "normalize-space((//div[@class='card gz-rep-card'])[2]//span[@class='gz-rep-phone-num']/text())"
        ).extract_first()

        contact_name_3 = resp.xpath(
            "normalize-space((//div[@class='card gz-rep-card'])[3]//div[@class='gz-member-repname ']/text())"
        ).extract_first()
        title_3 = resp.xpath(
            "normalize-space((//div[@class='card gz-rep-card'])[3]//div[@class='gz-member-reptitle']/text())"
        ).extract_first()
        phone_3 = resp.xpath(
            "normalize-space((//div[@class='card gz-rep-card'])[3]//span[@class='gz-rep-phone-num']/text())"
        ).extract_first()

        pprint(
            {
                "Business Name": business_name,
                "Category": category_string,
                "Street Address": street_address,
                "City": city,
                "State": state,
                "Zip Code": zip_code,
                "Phone": phone,
                "Fax": fax,
                "Phone List": phone_list,
                "Email": email,
                "Website": website,
                "About Section": about_section_string,
                "Facebook": facebook,
                "Twitter": twitter,
                "LinkedIn": linkedin,
                "All Social Media List": all_social_media_list,
                "Hours": hours,
                "Contact Name 1": contact_name_1,
                "Title 1": title_1,
                "Phone 1": phone_1,
                "Contact Name 2": contact_name_2,
                "Title 2": title_2,
                "Phone 2": phone_2,
                "Contact Name 3": contact_name_3,
                "Title 3": title_3,
                "Phone 3": phone_3,
            }
        )

        if self.count == 0:
            with open(self.file_path, "w", newline="", encoding="utf-8") as file:
                writer = csv.writer(file)
                writer.writerow(
                    [
                        "Business Name",
                        "Category",
                        "Street Address",
                        "City",
                        "State",
                        "Zip Code",
                        "Phone",
                        "Fax",
                        "Phone List",
                        "Email",
                        "Website",
                        "About Section",
                        "Facebook",
                        "Twitter",
                        "LinkedIn",
                        "All Social Media List",
                        "Hours",
                        "Contact Name 1",
                        "Title 1",
                        "Phone 1",
                        "Contact Name 2",
                        "Title 2",
                        "Phone 2",
                        "Contact Name 3",
                        "Title 3",
                        "Phone 3",
                        "Scraped URL",
                    ]
                )

        with open(self.file_path, "a", newline="", encoding="utf-8") as file:
            writer = csv.writer(file)
            writer.writerow(
                [
                    business_name,
                    category_string,
                    street_address,
                    city,
                    state,
                    zip_code,
                    phone,
                    fax,
                    ", ".join(phone_list),
                    email,
                    website,
                    about_section_string,
                    facebook,
                    twitter,
                    linkedin,
                    ", ".join(all_social_media_list),
                    hours_string,
                    contact_name_1,
                    title_1,
                    phone_1,
                    contact_name_2,
                    title_2,
                    phone_2,
                    contact_name_3,
                    title_3,
                    phone_3,
                    url,
                ]
            )
            self.count += 1
            print()
            print("Data Saved in CSV: ", self.count)
            print()


if __name__ == "__main__":
    scraper = Roanokechamber()
    urls = [
        "https://business.roanokechamber.org/list",
    ]
    for ul in urls:
        scraper.target_url(ul)
