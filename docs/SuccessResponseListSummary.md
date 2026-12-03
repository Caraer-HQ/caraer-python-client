# SuccessResponseListSummary

Represents a standard successful response with a message and optional data.

## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**message** | **str** | A message detailing the result of the operation. | [optional] 
**data** | [**List[Summary]**](Summary.md) | The data payload of the response, if any. | [optional] 

## Example

```python
from caraer_client.models.success_response_list_summary import SuccessResponseListSummary

# TODO update the JSON string below
json = "{}"
# create an instance of SuccessResponseListSummary from a JSON string
success_response_list_summary_instance = SuccessResponseListSummary.from_json(json)
# print the JSON string representation of the object
print(SuccessResponseListSummary.to_json())

# convert the object into a dict
success_response_list_summary_dict = success_response_list_summary_instance.to_dict()
# create an instance of SuccessResponseListSummary from a dict
success_response_list_summary_from_dict = SuccessResponseListSummary.from_dict(success_response_list_summary_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


