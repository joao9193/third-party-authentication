import graphene
from graphene_django import DjangoObjectType, DjangoListField
from .model import Connection, User

import graphene
from graphene_django.types import DjangoObjectType, ObjectType

class HandShake(ObjectType):
    """
    Objective:
        This is one of the query which is going to be executed
        The purpose is to get the token from the 3A to authenticate into the website
        If token, doesn't exist
        The redirect Link is generated
        - Redirect to the login page of 3A site
        - Redirect to the permission page for the website
    """
    token = graphene.String()
    redirect = graphene.String()

class DataRequest(DjangoObjectType):
    class Meta:
        model = User
class Query(ObjectType):
    handshake = graphene.Field(HandShake, domain=graphene.String())
    request = graphene.Field(DataRequest, token=graphene.String())
    # Resolver For Data Request

    def resolve_handshake(root, info, domain):
        """
        Returns token or redirect depending on the user's state
        """
        pass
    def resolve_request(root, info, token):
        """
        Return The Modified user model to the client website, according the the permissions

        """
        pass