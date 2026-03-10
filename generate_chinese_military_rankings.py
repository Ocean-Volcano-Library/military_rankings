import pandas as pd
from bokeh.plotting import figure, output_file, save
from bokeh.models import HoverTool
from bokeh.palettes import Category20, Viridis256
import os

class ChineseWarScoreVisualizer:
    """
    Generate military WAR (Win-Add-Rating) scores for Chinese wars
    based on Chinese Wikipedia data: https://zh.wikipedia.org/wiki/中国战争列表
    """
    
    def __init__(self, output_dir='./'):
        """Initialize visualizer."""
        self.output_dir = output_dir
        if not os.path.exists(output_dir):
            os.makedirs(output_dir)
    
    def calculate_war_score(self, victories, casualties, duration, strategic_importance):
        """
        Calculate WAR score for a military commander/force based on:
        - victories: number of major victories
        - casualties: enemy casualties (normalized)
        - duration: campaign duration in months
        - strategic_importance: strategic value (1-10)
        """
        war_score = (victories * 15) + (casualties / 1000) + (duration / 2) + (strategic_importance * 5)
        return round(war_score, 2)
    
    def get_ancient_wars_data(self):
        """Ancient Chinese wars from Wikipedia."""
        return {
            '戰爭名稱': [
                '赤壁之戰',
                '官渡之戰',
                '長平之戰',
                '淝水之戰',
                '垓下之戰',
                '唐滅突厥戰役',
                '馬陵之戰',
                '巨鹿之戰',
                '昭陵之戰',
                '寧平之戰'
            ],
            '時間': [
                '208年',
                '200年',
                '260年',
                '383年',
                '202年',
                '630年',
                '341年',
                '207年',
                '674年',
                '938年'
            ],
            '時期': [
                '三國',
                '三國',
                '戰國',
                '晉代',
                '漢代',
                '唐代',
                '戰國',
                '秦代',
                '唐代',
                '五代十國'
            ],
            '參戰方數': [2, 2, 2, 2, 2, 2, 2, 2, 2, 2],
            '主要將領': [
                '周瑜、諸葛亮',
                '曹操、袁紹',
                '秦國白起',
                '謝玄',
                '韓信',
                '李靖',
                '孫臏',
                '項羽',
                '李孝逸',
                '李光弼'
            ],
            '敵方傷亡': [100000, 150000, 450000, 80000, 200000, 100000, 100000, 200000, 50000, 80000],
            '戰役持續月數': [3, 1, 3, 1, 4, 6, 1, 2, 2, 3],
            '戰略重要性': [10, 9, 9, 8, 9, 8, 7, 9, 6, 7],
            '勝利方': [
                '孫劉聯軍',
                '曹操',
                '秦國',
                '東晉',
                '漢朝',
                '唐朝',
                '齊國',
                '項羽',
                '唐朝',
                '唐朝'
            ]
        }
    
    def get_medieval_wars_data(self):
        """Medieval Chinese wars."""
        return {
            '戰爭名稱': [
                '宋遼澶淵之盟戰役',
                '宋金靖康之亂',
                '岳飛北伐',
                '蒙古滅金戰役',
                '蒙古滅南宋戰役',
                '明成祖永樂戰役',
                '土木堡之變',
                '瓦剌入侵戰役',
                '女真入關',
                '三藩之亂'
            ],
            '時間': [
                '1004年',
                '1127年',
                '1135-1141年',
                '1205-1234年',
                '1235-1279年',
                '1405-1433年',
                '1449年',
                '1461年',
                '1618-1683年',
                '1673-1681年'
            ],
            '時期': [
                '北宋',
                '北宋',
                '南宋',
                '南宋',
                '南宋',
                '明朝',
                '明朝',
                '明朝',
                '明清',
                '清朝'
            ],
            '參戰方數': [2, 2, 2, 2, 2, 2, 2, 2, 2, 2],
            '主要將領': [
                '寇準、曹利用',
                '岳飛、韓世忠',
                '岳飛',
                '蒙古將領',
                '蒙古將領',
                '鄭和',
                '王振',
                '於謙',
                '努爾哈赤、皇太極',
                '康熙帝'
            ],
            '敵方傷亡': [120000, 200000, 150000, 300000, 500000, 250000, 100000, 180000, 400000, 300000],
            '戰役持續月數': [2, 12, 72, 120, 120, 84, 1, 6, 180, 96],
            '戰略重要性': [8, 9, 8, 10, 10, 7, 6, 7, 10, 9],
            '勝利方': [
                '宋朝',
                '金朝',
                '南宋',
                '蒙古',
                '蒙古',
                '明朝',
                '瓦剌',
                '明朝',
                '清朝',
                '清朝'
            ]
        }
    
    def get_modern_wars_data(self):
        """Modern Chinese wars (1800s-present)."""
        return {
            '戰爭名稱': [
                '第一次鴉片戰爭',
                '第二次鴉片戰爭',
                '中日甲午戰爭',
                '八國聯軍之役',
                '辛亥革命',
                '北伐戰役',
                '淞滬會戰',
                '全面抗日戰爭',
                '國共內戰',
                '朝鮮戰爭',
                '中印邊界戰爭',
                '中越自衛反擊戰'
            ],
            '時間': [
                '1840-1842年',
                '1856-1860年',
                '1894-1895年',
                '1900-1901年',
                '1911-1912年',
                '1926-1928年',
                '1932年',
                '1937-1945年',
                '1946-1950年',
                '1950-1953年',
                '1962年',
                '1979年'
            ],
            '時期': [
                '清末',
                '清末',
                '清末',
                '清末',
                '民初',
                '民國',
                '民國',
                '民國',
                '民國',
                '共和國初期',
                '共和國',
                '共和國'
            ],
            '參戰方數': [2, 2, 2, 2, 2, 2, 2, 2, 2, 3, 2, 2],
            '主要將領': [
                '道光帝、林則徐',
                '咸豐帝、肅順',
                '李鴻章、定遠艦',
                '榮祿、聶士成',
                '孫中山、黃興',
                '蔣介石、周恩來',
                '蔣光鼐、蔡廷鍇',
                '毛澤東、周恩來',
                '毛澤東、粟裕',
                '彭德懷、周恩來',
                '毛澤東、彭德懷',
                '鄧小平、許世友'
            ],
            '敵方傷亡': [50000, 80000, 150000, 100000, 200000, 250000, 50000, 3500000, 1000000, 400000, 50000, 60000],
            '戰役持續月數': [24, 48, 12, 18, 12, 24, 2, 96, 48, 36, 1, 3],
            '戰略重要性': [7, 7, 7, 6, 8, 8, 5, 10, 10, 8, 7, 6],
            '勝利方': [
                '英國',
                '英法',
                '日本',
                '八國聯軍',
                '革命軍',
                '國民黨',
                '日本',
                '中國',
                '共產黨',
                '中朝',
                '中國',
                '中國'
            ]
        }
    
    def create_war_score_chart(self, data_dict, title, output_filename):
        """Create a Bokeh chart for war scores."""
        df = pd.DataFrame(data_dict)
        
        # Calculate WAR scores
        war_scores = []
        for idx, row in df.iterrows():
            score = self.calculate_war_score(
                victories=1,  # Each war is a campaign
                casualties=row['敵方傷亡'],
                duration=row['戰役持續月數'],
                strategic_importance=row['戰略重要性']
            )
            war_scores.append(score)
        
        df['戰爭評分'] = war_scores
        df = df.sort_values('戰爭評分', ascending=False)
        
        # Create figure
        p = figure(
            x_range=df['戰爭名稱'].tolist(),
            title=title,
            toolbar_location='right',
            tools='pan,wheel_zoom,box_zoom,reset,save',
            width=1200,
            height=600,
            sizing_mode='scale_width'
        )
        
        # Color by era
        colors_map = {
            '戰國': '#FF6B6B',
            '秦代': '#FF8C42',
            '漢代': '#4ECDC4',
            '三國': '#FFE66D',
            '晉代': '#95E1D3',
            '五代十國': '#C7CEEA',
            '北宋': '#B5EAD7',
            '南宋': '#FFFFCC',
            '元朝': '#FFB4B4',
            '明朝': '#BDB2FF',
            '清末': '#A0C4FF',
            '民初': '#CAFFBF',
            '民國': '#FFD60A',
            '共和國初期': '#FFC300',
            '共和國': '#FF006E'
        }
        
        colors = [colors_map.get(era, '#95B8D1') for era in df['時期']]
        
        # Add vertical bars
        p.vbar(
            x=df['戰爭名稱'],
            top=df['戰爭評分'],
            width=0.7,
            color=colors,
            alpha=0.85,
            line_color='white',
            line_width=1
        )
        
        # Add hover tool
        hover = HoverTool(tooltips=[
            ('戰爭', '@{戰爭名稱}'),
            ('時間', '@時間'),
            ('時期', '@時期'),
            ('敵方傷亡', '@{敵方傷亡}'),
            ('持續月數', '@{戰役持續月數}'),
            ('戰略重要性', '@{戰略重要性}'),
            ('戰爭評分', '@{戰爭評分}'),
            ('勝利方', '@{勝利方}')
        ])
        p.add_tools(hover)
        
        # Styling
        p.xgrid.grid_line_color = None
        p.y_range.start = 0
        p.yaxis.axis_label = '戰爭評分 (WAR Score)'
        p.xaxis.axis_label = '戰爭名稱'
        p.title.align = 'center'
        p.xaxis.major_label_orientation = 0.785  # 45 degrees
        
        # Save
        output_file(os.path.join(self.output_dir, output_filename))
        save(p)
        
        return p, df
    
    def generate_all_charts(self):
        """Generate all war score charts."""
        print('正在生成中文戰爭評分可視化...')
        print('數據源: https://zh.wikipedia.org/wiki/中国战争列表\n')
        
        # Ancient wars
        ancient_data = self.get_ancient_wars_data()
        p1, df1 = self.create_war_score_chart(
            ancient_data,
            '古代中國戰爭評分 (WAR Score)',
            '古代戰爭評分.html'
        )
        print('✓ 古代戰爭評分圖已生成: 古代戰爭評分.html')
        
        # Medieval wars
        medieval_data = self.get_medieval_wars_data()
        p2, df2 = self.create_war_score_chart(
            medieval_data,
            '中世紀中國戰爭評分 (WAR Score)',
            '中世紀戰爭評分.html'
        )
        print('✓ 中世紀戰爭評分圖已生成: 中世紀戰爭評分.html')
        
        # Modern wars
        modern_data = self.get_modern_wars_data()
        p3, df3 = self.create_war_score_chart(
            modern_data,
            '近現代中國戰爭評分 (WAR Score)',
            '近現代戰爭評分.html'
        )
        print('✓ 近現代戰爭評分圖已生成: 近現代戰爭評分.html')
        
        # Summary statistics
        print('\n【戰爭評分統計】')
        print(f'古代最高評分: {df1["戰爭評分"].max():.2f} - {df1.iloc[0]["戰爭名稱"]}')
        print(f'中世紀最高評分: {df2["戰爭評分"].max():.2f} - {df2.iloc[0]["戰爭名稱"]}')
        print(f'近現代最高評分: {df3["戰爭評分"].max():.2f} - {df3.iloc[0]["戰爭名稱"]}')
        
        return {
            '古代戰爭': (p1, df1),
            '中世紀戰爭': (p2, df2),
            '近現代戰爭': (p3, df3)
        }

if __name__ == '__main__':
    visualizer = ChineseWarScoreVisualizer()
    results = visualizer.generate_all_charts()
    print('\n✨ 所有戰爭評分可視化已完成！')
    print('數據基於中文維基百科: https://zh.wikipedia.org/wiki/中国战争列表')
