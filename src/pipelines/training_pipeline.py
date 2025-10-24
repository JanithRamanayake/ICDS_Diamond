from src.components.data_ingestion import *
from src.components.data_transformation import *
from src.components.model_training import *



def __main__():

    logging.info("Training Pipeline Started...")

    try:

        df = data_ingestion()

        train, test = model_training_data_transformation(df)

        best_model = train_model(train)

        metrics, predictions = evaluate_model(best_model, test)

        logging.info("Training Piepline Finished...")
        logging.info(f"Model Performence: \n {metrics}")

    except Exception as e:
        logging.exception("Training Piepline Failed: %s", e)



if __name__=='__main__':
    __main__()