from rest_framework import serializers
from ..models import Quiz, Question

QUESTION_BASE_SERIALIZER_FIELDS = ['id', 'question_title', 'question_options', 'answer', 'created_at', 'updated_at']
QUESTION_LEAN_FIELDS = ['id', 'question_title', 'question_options', 'answer']

def validate_youtube_url(value: str) -> str:
        """
        Validates and normalizes a YouTube URL, returning its canonical format.
        Raises a validation error for unsupported URL patterns.
        """
        if "youtube.com/watch?v=" in value :
            video_id = value.split("v=")[1]
        elif "youtu.be/" in value:
            video_id = value.split("youtu.be/")[1].split("?")[0]
        else:
            raise serializers.ValidationError("Invalid Youtube URL format.")
        return f"https://www.youtube.com/watch?v={video_id}"

class QuizRequestSerializer(serializers.Serializer):
    """
    Serializer for requests that trigger quiz generation from a YouTube URL.
    """
    url = serializers.URLField(required=True)

    def validate_url(self, value):
        """
        Validates and normalizes the YouTube URL field.
        """
        return validate_youtube_url(value)

class QuestionBaseSerializer(serializers.ModelSerializer):
    """
    Base serializer for detailed question representations, including metadata.
    """
    class Meta:
        model = Question
        fields = QUESTION_BASE_SERIALIZER_FIELDS

class QuestionLeanSerializer(QuestionBaseSerializer):
    """
    Lightweight question serializer used for quiz retrieval and updates.
    """
    class Meta(QuestionBaseSerializer.Meta):
        fields = QUESTION_LEAN_FIELDS

class QuizBaseSerializer(serializers.ModelSerializer):
    """
    Base serializer for quiz objects, including metadata and related questions.
    """
    class Meta:
        model = Quiz
        fields = ['id', 'title', 'description', 'created_at', 'updated_at', 'video_url', 'questions']
    
    def validate_video_url(self, value):
        """
        Ensures the quiz's YouTube video URL is valid and normalized.
        """
        return validate_youtube_url(value)

class QuizResponsePostSerializer(QuizBaseSerializer):
    """
    Serializer used after quiz creation, returning full question details.
    """
    questions = QuestionBaseSerializer(many=True, read_only=True)

class QuizResponseRetrieveUpdateSerializer(QuizBaseSerializer):
    """
    Serializer used for retrieving and updating quizzes with lean question data.
    """
    questions = QuestionLeanSerializer(many=True, read_only=True)