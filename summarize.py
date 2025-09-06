from litellm import completion
from config import PROVIDER_MODEL as MODEL

def summarize(text, length="brief"):
    lengths = {"brief":"in 1–2 sentences","medium":"in 3–4 sentences","detailed":"in 5–6 sentences with key points"}
    r = completion(
        model=MODEL,
        messages=[
            {"role":"system","content":f"You are an expert summarizer. Summarize {lengths.get(length,'in 2–3 sentences')}"},
            {"role":"user","content":text}
        ],
        temperature=0.1, max_tokens=100,
    )
    return r.choices[0].message["content"].strip()

if __name__ == "__main__":
    sample = """  The Criminal Court on Wednesday sentenced the social media influencer Aniwat Prathumthin, known as “Nara Crepe Katoey”, to 18 months in prison for lese-majeste and Computer Crime Act violations, but suspended the sentence for two years.

The 26-year-old was charged in connection with posts and comments made on Facebook in 2020.

The court emphasised that the monarchy serves as a moral exemplar for Thai society, stating that the defendant’s actions undermined these values.

The court found the defendant guilty as charged, initially imposing a three-year sentence before reducing it to 18 months due to her confession.

Citing the defendant’s remorse and willingness to reform, the court suspended the prison sentence for two years, placing her under one year of probation with quarterly reporting requirements to probation officers.

The defendant must complete 24 hours of community service on significant royal anniversaries, including the birthday and death anniversary of His Majesty King Bhumibol Adulyadej The Great (Rama IX).

She is prohibited from committing similar offences during the probation period.

Following the ruling, Nara posted a message on Facebook expressing relief and gratitude for being given a second chance with the suspended sentence.

She later reflected on a previous decision to stop responding to negative comments after advice from her influencer friend Mix Chaloemsri, describing the experience as a valuable lesson. She apologised for past mistakes and expressed love for her supporters. (Story continues below)

The post included a screenshot of a money transfer from Mix for 555,555 baht, with wishes for future happiness and laughter.  

This was Nara’s second brush with the royal defamation law. In 2022 she and two others appeared in a TikTok video for a Lazada shopping promotion that appeared to mock a member of the Royal Family.

The ad drew widespread condemnation and led to a brief boycott of Lazada by some groups including the Royal Thai Army. Lazada subsequently apologised for the ad.

Nara and another defendant were later acquitted of lese-majeste. The Criminal Court noted that the original complaint was that the presenters in the ad appeared to be mocking Princess Chulabhorn, who is not covered by the lese-majeste law. A third defendant has reportedly fled Thailand and is seeking asylum abroad.
"""
    print(summarize(sample, "brief"))