import webapp2
import jinja2
import os

template_dir = os.path.join(os.path.dirname(__file__), 'templates')
jinja_env = jinja2.Environment(loader=jinja2.FileSystemLoader(template_dir))

posts = []

class MainHandler(webapp2.RequestHandler):
    def get(self):
        template = jinja_env.get_template('index.html')
        self.response.write(template.render({'posts': posts}))

    def post(self):
        content = self.request.get('content')
        if content:
            posts.append(content)
        self.redirect('/')

app = webapp2.WSGIApplication([
    ('/', MainHandler),
], debug=True)
