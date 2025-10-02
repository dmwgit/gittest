from os import name
import subprocess
from matplotlib import style
from matplotlib.pyplot import xlabel
import pygal
import pygal.config
import requests
import json
from pygal.style import LightColorizedStyle as LCS, LightenStyle as LS
from operator import itemgetter
def requestGit():
    datafile='web.json'
    lang='Java'
    url=f'https://api.github.com/search/repositories?q=language:{lang}&sort=stars'
    cmd=1
    if cmd==1:
        res=requests.get(url)
        print(f"Status code:{res.status_code}")
        data:dict=res.json()
        if res.status_code==200:
            with open(datafile,'w') as file:
                json.dump(data,file)
       
    else:
        with open(datafile,'r') as file:
            data=json.load(file)
        
    
    
    print(data.keys())
    print(f"total_count:{data['total_count']}\nincomplete_results:{data['incomplete_results']}")
    items=data['items']
    print(f"仓库数: {len(items)}")
    repo:dict=items[0]
    print(f"仓库信息数: {len(repo)}")
    # for k in repo.keys():
    #     print(k)
    # for repo_dict in items:
    #     print('\nName:', repo_dict['name'])
    #     print('Owner:', repo_dict['owner']['login'])
    #     print('Stars:', repo_dict['stargazers_count'])
    #     print('Repository:', repo_dict['html_url'])
    #     print('Description:', repo_dict['description'])
    
    # res=requests.get('https://api.github.com/rate_limit')
    # print(f"status_code:{res.status_code}")
    # print(f"data:{res.json()}")
    names=[]
    stars=[]
    
    for item in items:
        names.append(item['name'])
        info=dict()
        info['value']=item['stargazers_count']
        info['label']=item['description']
        info['xlink']=item['html_url']
        stars.append(info)
    sty=LS("#3BB8E6",base_style=LCS())

    sty.title_font_size=30
    sty.label_font_size=10
    sty.major_label_font_size=15
    
    cfg=pygal.Config()
    cfg.style=sty
    cfg.x_label_rotation=45
    cfg.show_legend=False


    cfg.truncate_label=15
    cfg.show_x_guides=False
    cfg.width=1000
    #cfg.style.title_font_size = 100
    
    chart=pygal.Bar(cfg,style=sty)
    chart.x_title='项目'
    chart.y_title='星数'
    chart.title=f'{lang}-{len(items)}-{len(repo)}'
    
    chart.x_labels=names
    chart.add('',stars)
    path='python.svg'
    chart.render_to_file(path)
    subprocess.run(['explorer', path])
    
        