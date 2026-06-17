# to render html files
from django.http import HttpResponse
import random
from articles.models import Article
from django.template.loader import render_to_string, get_template

def home_view(request,  *args, **kwargs):
    """
    Take in a request
    return HTML as a Response
    """
  
    article_obj = Article.objects.get(id = 2)
    article_queryset = Article.objects.all()
    
    
    context = {
       "object_list": article_queryset,
       "title" : article_obj.title,
       "id" : article_obj.id,
       "content " : article_obj.content

    }
    tpml = get_template('home-view.html')
    tpml_string = tpml.render(context=context)
    number = random.randint(10, 100)
    name = "HOME_PAGE"
    HTML_STRING = render_to_string("home-view.html", context=context)
   #  HTML_STRING = """
   #  <h1>
   #  {title} {content}
   #  </h1>
   #  """.format(**context)
   
    return HttpResponse(HTML_STRING)