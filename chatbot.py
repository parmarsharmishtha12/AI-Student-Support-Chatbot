from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity

from database import get_all_faqs


class StudentChatbot:

    def __init__(self):

        self.faqs = get_all_faqs()

        if self.faqs:

            self.questions = [
                faq[2]
                for faq in self.faqs
            ]

            self.vectorizer = TfidfVectorizer(
                lowercase=True,
                stop_words="english"
            )

            self.question_vectors = (
                self.vectorizer.fit_transform(
                    self.questions
                )
            )

        else:

            self.questions = []

            self.vectorizer = None

            self.question_vectors = None


    def get_response(self, user_question):

        if not self.faqs:

            return (
                "Sorry, the knowledge base is currently empty."
            ), 0


        user_vector = self.vectorizer.transform(
            [user_question]
        )


        similarities = cosine_similarity(
            user_vector,
            self.question_vectors
        )


        best_match_index = similarities.argmax()

        best_score = similarities[
            0,
            best_match_index
        ]


        # Minimum similarity required
        if best_score < 0.25:

            return (
                "I'm sorry, I couldn't find a suitable answer "
                "to your question. Please contact the relevant "
                "college department for further assistance."
            ), best_score


        answer = self.faqs[
            best_match_index
        ][3]


        return answer, best_score