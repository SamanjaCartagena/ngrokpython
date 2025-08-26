# -*- coding: utf-8 -*-
"""
Created on Tue Aug 26 00:32:42 2025

@author: c.samanja09
"""

from flask import *

app=Flask(__name__)

@app.route('/',methods=['GET'] )
def home_page():
    data_set={'Page':'Home','Message':'Turtle Code (GET)'}
    
    return data_set

if __name__=='__main__':
    app.run(port=7777)