from rest_framework import serializers

from apps.chat.models import DocumentChat


class DocumentChatSerializer(serializers.ModelSerializer):
    class Meta:
        model = DocumentChat
        fields = [
            "id",
            "organization",
            "user",
            "document",
            "document_version",
            "question",
            "response",
            "created_at",
        ]
        read_only_fields = [
            "id",
            "organization",
            "user",
            "document",
            "document_version",
            "response",
            "created_at",
        ]


class DocumentChatCreateSerializer(serializers.Serializer):
    document_id = serializers.IntegerField()
    question = serializers.CharField()


