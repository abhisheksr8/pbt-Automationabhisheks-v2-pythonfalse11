from pyspark.sql import *
from pyspark.sql.functions import *
from pyspark.sql.types import *
from automationabhishekspbtno_v2pythonfalse11.config.ConfigStore import *
from automationabhishekspbtno_v2pythonfalse11.functions import *
from prophecy.utils import *
from automationabhishekspbtno_v2pythonfalse11.graph import *

def pipeline(spark: SparkSession) -> None:
    df_s3_source_dataset = s3_source_dataset(spark)
    register_customer_lookup(spark, df_s3_source_dataset)
    df_select_all_tempview = select_all_tempview(spark, df_s3_source_dataset)
    df_concat_customer_config_fields = concat_customer_config_fields(spark, df_s3_source_dataset)
    df_pass_through_with_log = pass_through_with_log(spark, df_concat_customer_config_fields)

def main():
    spark = SparkSession.builder\
                .enableHiveSupport()\
                .appName("AutomationabhisheksPBT_v2-pythonfalse11")\
                .getOrCreate()
    Utils.initializeFromArgs(spark, parse_args())
    spark.conf.set("prophecy.metadata.pipeline.uri", "pipelines/AutomationabhisheksPBTNo_v2-pythonfalse11")
    spark.conf.set("spark.default.parallelism", "4")
    spark.conf.set("spark.sql.legacy.allowUntypedScalaUDF", "true")
    registerUDFs(spark)
    
    MetricsCollector.instrument(
        spark = spark,
        pipelineId = "pipelines/AutomationabhisheksPBTNo_v2-pythonfalse11",
        config = Config
    )(
        pipeline
    )

if __name__ == "__main__":
    main()
