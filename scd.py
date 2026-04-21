from pyspark.sql import SparkSession
from pyspark.sql.functions import *
from pyspark.sql.types import *


spark = SparkSession.builder.appName("scd_type_2_isactive").getOrCreate()

target_data=[
    (1,2,"AP",1),
    (2,3,"TS",1)
]
target_cols=["CustomerID","CardID","State","IsActive"]

incoming_data=[
    (1,2,"AP",1),
    (2,3,"KA",1),
    (3,4,"KA",1)
]
incoming_cols=["CustomerID","CardID","State"]

in_df=spark.createDataFrame(incoming_data,incoming_cols)
tg_df=spark.createDataFrame(target_data,target_cols)

in_df.show()
tg_df.show()
