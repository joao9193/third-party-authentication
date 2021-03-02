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