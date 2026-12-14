import pathlib
import sys
import unittest

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent.parent / "skills/puppy/scripts"))
from search_pubmed import build_query, is_about_dogs, parse_articles

XML = b"""<PubmedArticleSet><PubmedArticle><MedlineCitation><PMID>123</PMID><Article>
<Journal><JournalIssue><PubDate><MedlineDate>2019 Jan-Feb</MedlineDate></PubDate></JournalIssue><ISOAbbreviation>J Dog</ISOAbbreviation></Journal>
<ArticleTitle>Barking in <i>dogs</i></ArticleTitle><Abstract><AbstractText>Part one.</AbstractText><AbstractText>Part two.</AbstractText></Abstract>
<AuthorList><Author><LastName>Kim</LastName></Author></AuthorList><PublicationTypeList><PublicationType>Review</PublicationType></PublicationTypeList>
</Article></MedlineCitation></PubmedArticle></PubmedArticleSet>"""


class Tests(unittest.TestCase):
    def test_query_adds_species_and_size(self):
        query = build_query("barking", "small", 2015)
        self.assertIn("(barking)", query)
        self.assertIn("puppies[tiab]", query)
        self.assertIn('"toy breed"', query)
        self.assertIn("2015:3000[dp]", query)

    def test_any_size_adds_no_size_term(self):
        self.assertNotIn("toy breed", build_query("barking", "any"))

    def test_parse_handles_inline_tags_and_medline_date(self):
        record = parse_articles(XML)[0]
        self.assertEqual(record["title"], "Barking in dogs")
        self.assertEqual(record["year"], "2019")
        self.assertEqual(record["first_author"], "Kim")
        self.assertEqual(record["abstract"], "Part one. Part two.")

    def test_rejects_non_dog_papers(self):
        self.assertFalse(is_about_dogs({"title": "Learning in the cockroach", "abstract": "Doggedly tested."}))
        self.assertTrue(is_about_dogs({"title": "Puppy growth", "abstract": ""}))


if __name__ == "__main__":
    unittest.main()
