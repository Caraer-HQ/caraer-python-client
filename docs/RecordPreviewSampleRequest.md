# RecordPreviewSampleRequest


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**object** | **str** |  | [optional] 
**record_uuid** | **str** |  | [optional] 
**config** | [**CmsPreviewConfiguration**](CmsPreviewConfiguration.md) |  | [optional] 

## Example

```python
from caraer_client.models.record_preview_sample_request import RecordPreviewSampleRequest

# TODO update the JSON string below
json = "{}"
# create an instance of RecordPreviewSampleRequest from a JSON string
record_preview_sample_request_instance = RecordPreviewSampleRequest.from_json(json)
# print the JSON string representation of the object
print(RecordPreviewSampleRequest.to_json())

# convert the object into a dict
record_preview_sample_request_dict = record_preview_sample_request_instance.to_dict()
# create an instance of RecordPreviewSampleRequest from a dict
record_preview_sample_request_from_dict = RecordPreviewSampleRequest.from_dict(record_preview_sample_request_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


