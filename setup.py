from setuptools import setup, find_packages

setup(
	name='code-coverage-monitor',
	version='0.1.0',
	packages=find_packages(),
	install_requires=[
		'coverage',
		'matplotlib',
	],
	entry_points={
		'console_scripts': [
			'code-coverage-monitor=main:main',
		],
	},
)