import matplotlib.pyplot as plt
import numpy as np
#fig, ax = plt.subplots()  
#ax.grid(1)     
#fig = plt.figure()             # an empty figure with no Axes
#fig, axs = plt.subplot_mosaic([['left', 'right_top'],
#                              ['left', 'right_bottom']])   
#ax.plot([1, 2, 3, 4], [1, 4, 2, 3])  # Plot some data on the Axes.
np.random.seed(19680801)  # seed the random number generator.
'''
data = {'a': np.arange(50),
        'c': np.random.randint(0, 50, 50),
        'd': np.random.randn(50)}
data['b'] = data['a'] + 10 * np.random.randn(50)
data['d'] = np.abs(data['d']) * 100

fig, ax = plt.subplots(figsize=(5, 2.7), layout='constrained')
ax.scatter('a', 'b', c='c', s='d', data=data)
ax.set_xlabel('entry a')
ax.set_ylabel('entry b')
plt.show()                           # Show the figure.;
'''

zip_codes = [98188, 98105, 98108, 98126]
kc_tax_zip = kc_tax0.loc[kc_tax0.ZipCode.isin(zip_codes),:]
kc_tax_zip
def hexbin(x, y, color, **kwargs):
 cmap = sns.light_palette(color, as_cmap=True)
 plt.hexbin(x, y, gridsize=25, cmap=cmap, **kwargs)
g = sns.FacetGrid(kc_tax_zip, col='ZipCode', col_wrap=2)
g.map(hexbin, 'SqFtTotLiving', 'TaxAssessedValue',
 extent=[0, 3500, 0, 700000])
g.set_axis_labels('Общая площадь, кв. футы', 'Налогооблагаемая стоимость')
g.set_titles('Zip code {col_name:.0f}')