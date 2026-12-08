from pyspark.sql.functions import*
spark.conf.set(
    "fs.azure.account.key.tatastorage12.dfs.core.windows.net",
    "<YOUR_STORAGE_KEY>"
storage_key ="<YOUR_STORAGE_KEY>"

spark.conf.set(
    "fs.azure.account.key.tatastorage12.dfs.core.windows.net",
    storage_key,
)
filename=dbutils.fs.ls("abfss://bronz@tatastorage12.dfs.core.windows.net/")[0].name
filename
df=spark.read.parquet(f"abfss://bronz@tatastorage12.dfs.core.windows.net/{filename}")
df.display()
df = df.withColumn("country", initcap(df['Country']))
df = df.withColumn("ProductCategory", initcap(df['ProductCategory']))
df = df.withColumn("ProductName", initcap(df['ProductName']))
df = df.withColumn("SalesRegion", initcap(df['SalesRegion']))
df = df.withColumn("CustomerName", initcap(df['CustomerName']))

df.display()
df=df.dropna(how='all')
df.display()
df=df.dropDuplicates()
df.display()
df.write.format('parquet').mode('overwrite').option("path","abfss://silver@tatastorage12.dfs.core.windows.net/silverdata").save()
