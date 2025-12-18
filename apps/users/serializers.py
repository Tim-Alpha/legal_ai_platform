from django.contrib.auth import get_user_model
from drf_spectacular.utils import extend_schema_serializer
from rest_framework import serializers

from apps.common.enums import RoleChoices
from apps.common.models import Membership, Organization

User = get_user_model()


@extend_schema_serializer(
    description="User details including their organization and role information."
)
class UserSerializer(serializers.ModelSerializer):
    organization_name = serializers.CharField(
        source="membership.organization.name",
        read_only=True,
        help_text="Name of the organization this user belongs to",
    )
    role = serializers.CharField(
        source="membership.role",
        read_only=True,
        help_text="User's role: admin, lawyer, or viewer",
    )

    class Meta:
        model = User
        fields = [
            "id",
            "username",
            "email",
            "first_name",
            "last_name",
            "is_active",
            "date_joined",
            "organization_name",
            "role",
        ]
        read_only_fields = ["id", "date_joined"]


@extend_schema_serializer(
    description="Data required to create a new user. This will create both the User account and their Membership (linking them to an organization with a role) in one request."
)
class UserCreateSerializer(serializers.Serializer):
    username = serializers.CharField(
        max_length=150, help_text="Unique username for login"
    )
    email = serializers.EmailField(
        required=False, allow_blank=True, help_text="User's email address (optional)"
    )
    password = serializers.CharField(
        write_only=True,
        min_length=8,
        help_text="User password (minimum 8 characters)",
    )
    first_name = serializers.CharField(
        max_length=150,
        required=False,
        allow_blank=True,
        help_text="User's first name (optional)",
    )
    last_name = serializers.CharField(
        max_length=150,
        required=False,
        allow_blank=True,
        help_text="User's last name (optional)",
    )
    organization_id = serializers.IntegerField(
        help_text="ID of the organization this user will belong to"
    )
    role = serializers.ChoiceField(
        choices=RoleChoices.choices,
        help_text="User's role: 'admin' (full access), 'lawyer' (can upload docs and query AI), or 'viewer' (read-only)",
    )

    def create(self, validated_data):
        org_id = validated_data.pop("organization_id")
        role = validated_data.pop("role")
        password = validated_data.pop("password")

        try:
            organization = Organization.objects.get(id=org_id)
        except Organization.DoesNotExist:
            raise serializers.ValidationError({"organization_id": "Organization does not exist."})

        user = User.objects.create_user(password=password, **validated_data)

        Membership.objects.create(
            user=user,
            organization=organization,
            role=role,
        )

        return user


@extend_schema_serializer(
    description="Membership details showing the relationship between a user, organization, and role."
)
class MembershipSerializer(serializers.ModelSerializer):
    username = serializers.CharField(
        source="user.username", read_only=True, help_text="Username of the member"
    )
    organization_name = serializers.CharField(
        source="organization.name",
        read_only=True,
        help_text="Name of the organization",
    )

    class Meta:
        model = Membership
        fields = [
            "id",
            "user",
            "username",
            "organization",
            "organization_name",
            "role",
            "created_at",
            "updated_at",
        ]
        read_only_fields = ["id", "created_at", "updated_at"]


@extend_schema_serializer(
    description="Data required to create a membership linking an existing user to an organization with a role."
)
class MembershipCreateSerializer(serializers.Serializer):
    user_id = serializers.IntegerField(
        help_text="ID of the user to assign to the organization"
    )
    organization_id = serializers.IntegerField(
        help_text="ID of the organization the user will belong to"
    )
    role = serializers.ChoiceField(
        choices=RoleChoices.choices,
        help_text="Role to assign: 'admin', 'lawyer', or 'viewer'",
    )

    def create(self, validated_data):
        user_id = validated_data.pop("user_id")
        org_id = validated_data.pop("organization_id")
        role = validated_data.pop("role")

        try:
            user = User.objects.get(id=user_id)
        except User.DoesNotExist:
            raise serializers.ValidationError({"user_id": "User does not exist."})

        try:
            organization = Organization.objects.get(id=org_id)
        except Organization.DoesNotExist:
            raise serializers.ValidationError({"organization_id": "Organization does not exist."})

        if Membership.objects.filter(user=user).exists():
            raise serializers.ValidationError({"user_id": "User already has a membership."})

        return Membership.objects.create(
            user=user,
            organization=organization,
            role=role,
        )

