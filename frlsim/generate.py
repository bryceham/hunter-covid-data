import frontmatter
import hashlib
from jinja2 import Markup
from markdown import markdown
import os
import subprocess

def generate(core):
	
	# Indexes
	
	core.render('index.html', 'frlsim/index.html')
	core.render('cases/', 'frlsim/cases.html')
	core.render('testing/', 'frlsim/testing.html')
	core.render('vaccination/', 'frlsim/vaccination.html')
	core.render('lgas/', 'frlsim/lga.html')
	core.render('about/', 'frlsim/about.html')
    
    # LGAs
    
	core.render('lgas/lakemac/', 'frlsim/lgas/lakemac.html')
    core.render('lgas/newcastle/', 'frlsim/lgas/newcastle.html')
