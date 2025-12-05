import spacy
import requests

def extract_entities(text):
    """
    Extracts named entities from a given text using spaCy.

    Args:
        text (str): The input text.

    Returns:
        list: A list of tuples, where each tuple contains the entity text and its label.
    """
    nlp = spacy.load("en_core_web_sm")
    doc = nlp(text)
    entities = [(ent.text, ent.label_) for ent in doc.ents]
    return entities

def fetch_politifact_article(url):
    """
    Fetches the text content of a Politifact article from a given URL.
    This is a placeholder function.  In a real application, this would
    scrape the article content from the Politifact website.  For this
    example, it returns a synthetic article.

    Args:
        url (str): The URL of the Politifact article.

    Returns:
        str: The text content of the article.
    """
    # Synthetic Politifact article for demonstration purposes
    synthetic_article = """
    President Biden claimed that inflation was transitory. However, 
    economist Paul Krugman disagreed, stating that it would be more persistent.
    The claim originated from a speech in Washington D.C. on July 4th.
    PolitiFact rated the claim as False.
    """
    return synthetic_article

def main():
    """
    Main function to demonstrate entity extraction from a Politifact article.
    """
    article_url = "https://www.politifact.com/factchecks/example" # Placeholder URL
    article_text = fetch_politifact_article(article_url)
    entities = extract_entities(article_text)

    print("Extracted Entities:")
    for entity, label in entities:
        print(f"- {entity}: {label}")

if __name__ == "__main__":
    main()