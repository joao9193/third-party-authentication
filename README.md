# Third Party Verification
This is a server based solution for providing third party authentication for websites and application, it can also be used as a 2-factor authentication agent, for other apps.

## Filesystem
root
- app.py `Here we declare all the routes or combine blueprints`
- wsgi.py `Required for starting the server`
- Makefile `Easy installation and execution on linux systems`


## Functionality
Don't know figuring it out😅

## Implementation
### Technology to check
- SAML
- OAuth

### Workflow
- All the authentication is processed by the identity provider
- The original site redirects to the IdP
- All the information is managed by the IdP provided token
- This token must change over time and the user must be forced to login again

## References
- https://docs.oracle.com/cd/E37459_01/E37463/html/third-party-auth.html
- https://developer.okta.com/docs/concepts/saml/
- https://www.okta.com/identity-101/saml-vs-oauth/#:~:text=SAML%20vs.-,OAuth%3A%20Comparison%20and%20Differences,SAML)%20is%20an%20authentication%20process.&text=Both%20applications%20can%20be%20used,be%20specific%20to%20an%20application
- https://www.secureauth.com/blog/an-introduction-to-saml-security-assertion-markup-language/
- https://www.digitalocean.com/community/tutorials/an-introduction-to-oauth-2
- https://www.digitalocean.com/community/tutorials/how-to-deploy-django-to-app-platform

- https://www.youtube.com/watch?v=tUqUdu0Sjyc
- https://www.b-list.org/weblog/2006/jun/06/django-tips-extending-user-model/

- https://docs.djangoproject.com/en/dev/topics/auth/customizing/#extending-the-existing-user-model

- https://github.com/wsvincent/django-custom-user-model
- https://www.caktusgroup.com/blog/2019/04/26/how-switch-custom-django-user-model-mid-project/#:~:text=You%20can%20rename%20it%20later%20if%20you%20like.&text=You%20should%20end%20up%20with,%2Fmigrations%2F0001_initial.py.&text=If%20you're%20using%20an,that%20holds%20your%20user%20model.
- https://overiq.com/django-1-10/django-creating-users-using-usercreationform/#:~:text=Here%20we%20are%20defining%20four,default%20widget%20of%20the%20field.

