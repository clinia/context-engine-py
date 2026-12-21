# This file is auto-generated. Do not edit manually.
# Generated from the Context Engine OpenAPI spec.

from __future__ import annotations

from typing import Any, Literal

from pydantic import TypeAdapter

from .._http import AsyncHttpClient, HttpClient
from ..generated.models import IngestFhirBody, Ingestion, IngestionList, IngestSessionsBody

_INGESTION: TypeAdapter[Ingestion] = TypeAdapter(Ingestion)
_INGESTION_LIST: TypeAdapter[IngestionList] = TypeAdapter(IngestionList)


class IngestResource:
    def __init__(self, http: HttpClient) -> None:
        self._http = http

    def list_ingestions(
        self,
        patient_id: str,
        *,
        page: int | None = None,
        per_page: int | None = None,
        sort: Literal["receivedAt"] | None = None,
        order: Literal["asc", "desc"] | None = None,
        status: list[Literal["pending", "processing", "succeeded", "partial", "failed"]]
        | None = None,
    ) -> IngestionList:
        """List ingestions.

        This patient's submissions, newest arrival first by default. `status` is derived per
        submission from the work it started, so filtering on it is also how to ask what is
        outstanding: `?status=pending,processing` returns everything still to settle, and its
        `meta.total` is the count — zero means this patient's data has settled.
        """
        return self._http.request(
            "GET",
            "/v1/patients/{patientId}/ingestions",
            path_params={"patientId": patient_id},
            query={
                "page": page,
                "perPage": per_page,
                "sort": sort,
                "order": order,
                "status": status,
            },
            cast_to=_INGESTION_LIST,
        )

    def get_ingestion(self, patient_id: str, ingestion_id: str) -> Ingestion:
        """Get an ingestion.

        One submission and where its work stands. `status` is derived from the work the
        submission started, so this is the handle to poll after submitting — it stays valid for
        the life of that work.
        """
        return self._http.request(
            "GET",
            "/v1/patients/{patientId}/ingestions/{ingestionId}",
            path_params={"patientId": patient_id, "ingestionId": ingestion_id},
            cast_to=_INGESTION,
        )

    def delete_fhir_r4(self, patient_id: str, resource_type: str, id: str) -> Ingestion:
        """Delete a FHIR R4 resource.

        Deletes one FHIR R4 resource, identified by its `resourceType` and `id`. The response is
        a receipt: the patient graph changes once the ingestion settles, so poll the ingestion
        to follow it. Sending the resource again afterwards creates it anew.
        """
        return self._http.request(
            "DELETE",
            "/v1/patients/{patientId}/ingestions/fhir/r4/{resourceType}/{id}",
            path_params={"patientId": patient_id, "resourceType": resource_type, "id": id},
            cast_to=_INGESTION,
        )

    def delete_fhir_r5(self, patient_id: str, resource_type: str, id: str) -> Ingestion:
        """Delete a FHIR R5 resource.

        Deletes one FHIR R5 resource, identified by its `resourceType` and `id`. The response is
        a receipt: the patient graph changes once the ingestion settles, so poll the ingestion
        to follow it. Sending the resource again afterwards creates it anew.
        """
        return self._http.request(
            "DELETE",
            "/v1/patients/{patientId}/ingestions/fhir/r5/{resourceType}/{id}",
            path_params={"patientId": patient_id, "resourceType": resource_type, "id": id},
            cast_to=_INGESTION,
        )

    def delete_cda_r2_set(self, patient_id: str, set_id: str) -> Ingestion:
        """Delete every CDA R2 document of a set.

        Deletes every CDA R2 document with this `setId`. A document sent without a `setId` is a
        set of its own, named by its `ClinicalDocument/id`. The response is a receipt: the
        patient graph changes once the ingestion settles, so poll the ingestion to follow it.
        """
        return self._http.request(
            "DELETE",
            "/v1/patients/{patientId}/ingestions/cda/r2/sets/{setId}",
            path_params={"patientId": patient_id, "setId": set_id},
            cast_to=_INGESTION,
        )

    def delete_cda_r2(self, patient_id: str, document_id: str) -> Ingestion:
        """Delete a CDA R2 document.

        Deletes one CDA R2 document, identified by its `ClinicalDocument/id`. The response is a
        receipt: the patient graph changes once the ingestion settles, so poll the ingestion to
        follow it. Sending the document again afterwards creates it anew.
        """
        return self._http.request(
            "DELETE",
            "/v1/patients/{patientId}/ingestions/cda/r2/clinical-documents/{documentId}",
            path_params={"patientId": patient_id, "documentId": document_id},
            cast_to=_INGESTION,
        )

    def delete_file(self, patient_id: str, file_id: str) -> Ingestion:
        """Delete a file.

        Deletes one file, every version of it, identified by its `fileId`. The response is a
        receipt: the patient graph changes once the ingestion settles, so poll the ingestion to
        follow it. Sending a file under that `fileId` afterwards creates it anew.
        """
        return self._http.request(
            "DELETE",
            "/v1/patients/{patientId}/ingestions/files/{fileId}",
            path_params={"patientId": patient_id, "fileId": file_id},
            cast_to=_INGESTION,
        )

    def ingest_fhir_r4(self, patient_id: str, body: IngestFhirBody | dict[str, Any]) -> Ingestion:
        """Ingest FHIR R4.

        Submits a FHIR R4 Bundle or a single resource. The response is a receipt: ingestion
        continues after it is returned, so poll the ingestion to follow it. The version is part
        of the path because a Bundle does not state which FHIR release it is written against.

        Each resource is a record named by its `resourceType` and `id`, which every resource
        must carry. Sending a resource again under the same `resourceType` and `id` replaces it
        and sending it unchanged changes nothing. A Bundle entry with `request.method` `DELETE`,
        a `request.url` such as `Condition/cond-42` and no resource deletes that resource; one
        naming a resource the patient does not have deletes nothing and is listed in `intake` as
        `ignored` with reason `not_found`.
        """
        return self._http.request(
            "POST",
            "/v1/patients/{patientId}/ingestions/fhir/r4",
            path_params={"patientId": patient_id},
            json=body,
            cast_to=_INGESTION,
        )

    def ingest_fhir_r5(self, patient_id: str, body: IngestFhirBody | dict[str, Any]) -> Ingestion:
        """Ingest FHIR R5.

        Submits a FHIR R5 Bundle or a single resource. The response is a receipt: ingestion
        continues after it is returned, so poll the ingestion to follow it. The version is part
        of the path because a Bundle does not state which FHIR release it is written against.

        Each resource is a record named by its `resourceType` and `id`, which every resource
        must carry. Sending a resource again under the same `resourceType` and `id` replaces it
        and sending it unchanged changes nothing. A Bundle entry with `request.method` `DELETE`,
        a `request.url` such as `Condition/cond-42` and no resource deletes that resource; one
        naming a resource the patient does not have deletes nothing and is listed in `intake` as
        `ignored` with reason `not_found`.
        """
        return self._http.request(
            "POST",
            "/v1/patients/{patientId}/ingestions/fhir/r5",
            path_params={"patientId": patient_id},
            json=body,
            cast_to=_INGESTION,
        )

    def ingest_cda_r2(self, patient_id: str, content: str) -> Ingestion:
        """Ingest CDA R2.

        Submits CDA R2 documents as XML. Post one document as the request body with
        `Content-Type: application/cda+xml`, or several as `multipart/form-data` with one
        `documents` part per document.

        The response is a receipt: ingestion continues after it is returned, so poll the
        ingestion to follow it. `intake` comes back index-aligned with the documents you sent,
        so it stays clear which document held what — and if any document cannot be parsed the
        whole request is rejected and nothing is stored.

        Each document is a record named by its `ClinicalDocument/id`, which every document must
        carry. Sending a document again under the same `id` replaces it, and sending it
        unchanged changes nothing.
        """
        return self._http.request(
            "POST",
            "/v1/patients/{patientId}/ingestions/cda/r2",
            path_params={"patientId": patient_id},
            content=content,
            content_type="application/cda+xml",
            cast_to=_INGESTION,
        )

    def ingest_sessions(
        self, patient_id: str, body: IngestSessionsBody | dict[str, Any]
    ) -> Ingestion:
        """Ingest sessions.

        Submits one or more conversation transcripts. Each transcript is stored as a session —
        under the `sessionId` it declares, or a generated one — and the patient's memories are
        formed from it as ingestion proceeds.

        The response is a receipt: ingestion continues after it is returned, so poll the
        ingestion to follow it. `intake` comes back index-aligned with the sessions you sent,
        each item naming the session its transcript was stored under.

        Resending a session under the same `sessionId` is safe: messages already stored are
        recognised and not staged again, and turns added at the end are appended. A transcript
        without a `sessionId` always opens a new session. A transcript that edits, removes or
        reorders stored turns is refused. If any transcript is refused, the whole request is
        rejected and nothing is stored.
        """
        return self._http.request(
            "POST",
            "/v1/patients/{patientId}/ingestions/sessions",
            path_params={"patientId": patient_id},
            json=body,
            cast_to=_INGESTION,
        )

    def ingest_files(self, patient_id: str, body: dict[str, Any]) -> Ingestion:
        """Ingest files.

        Submits PDF, TIFF, JPEG or PNG files as `multipart/form-data`, one `files` part per
        file. Text is extracted page by page after the response is returned.

        A request holds at most 5 files and 64 MB in total; over either limit it is answered
        `413` and nothing is stored. A file over 64 MB or 50 pages is skipped and its `intake`
        entry is `ignored` with reason `over_limit`, while the other files are still ingested.

        Name each file with a `fileIds` field, one per file in the same order as `files`, such
        as the id of the document in your own system. Send a `fileIds` value for every file or
        for none; a file sent without one gets a generated id. Sending a file again under the
        same `fileId` with other content replaces it, and sending the same content changes
        nothing, whatever its filename.

        The response is a receipt: ingestion continues after it is returned, so poll the
        ingestion to follow it. `intake` comes back index-aligned with the files you sent, each
        item carrying its file's `fileId` and counting its pages once the file is read.
        """
        return self._http.request(
            "POST",
            "/v1/patients/{patientId}/ingestions/files",
            path_params={"patientId": patient_id},
            multipart=body,
            cast_to=_INGESTION,
        )


class AsyncIngestResource:
    def __init__(self, http: AsyncHttpClient) -> None:
        self._http = http

    async def list_ingestions(
        self,
        patient_id: str,
        *,
        page: int | None = None,
        per_page: int | None = None,
        sort: Literal["receivedAt"] | None = None,
        order: Literal["asc", "desc"] | None = None,
        status: list[Literal["pending", "processing", "succeeded", "partial", "failed"]]
        | None = None,
    ) -> IngestionList:
        """List ingestions.

        This patient's submissions, newest arrival first by default. `status` is derived per
        submission from the work it started, so filtering on it is also how to ask what is
        outstanding: `?status=pending,processing` returns everything still to settle, and its
        `meta.total` is the count — zero means this patient's data has settled.
        """
        return await self._http.request(
            "GET",
            "/v1/patients/{patientId}/ingestions",
            path_params={"patientId": patient_id},
            query={
                "page": page,
                "perPage": per_page,
                "sort": sort,
                "order": order,
                "status": status,
            },
            cast_to=_INGESTION_LIST,
        )

    async def get_ingestion(self, patient_id: str, ingestion_id: str) -> Ingestion:
        """Get an ingestion.

        One submission and where its work stands. `status` is derived from the work the
        submission started, so this is the handle to poll after submitting — it stays valid for
        the life of that work.
        """
        return await self._http.request(
            "GET",
            "/v1/patients/{patientId}/ingestions/{ingestionId}",
            path_params={"patientId": patient_id, "ingestionId": ingestion_id},
            cast_to=_INGESTION,
        )

    async def delete_fhir_r4(self, patient_id: str, resource_type: str, id: str) -> Ingestion:
        """Delete a FHIR R4 resource.

        Deletes one FHIR R4 resource, identified by its `resourceType` and `id`. The response is
        a receipt: the patient graph changes once the ingestion settles, so poll the ingestion
        to follow it. Sending the resource again afterwards creates it anew.
        """
        return await self._http.request(
            "DELETE",
            "/v1/patients/{patientId}/ingestions/fhir/r4/{resourceType}/{id}",
            path_params={"patientId": patient_id, "resourceType": resource_type, "id": id},
            cast_to=_INGESTION,
        )

    async def delete_fhir_r5(self, patient_id: str, resource_type: str, id: str) -> Ingestion:
        """Delete a FHIR R5 resource.

        Deletes one FHIR R5 resource, identified by its `resourceType` and `id`. The response is
        a receipt: the patient graph changes once the ingestion settles, so poll the ingestion
        to follow it. Sending the resource again afterwards creates it anew.
        """
        return await self._http.request(
            "DELETE",
            "/v1/patients/{patientId}/ingestions/fhir/r5/{resourceType}/{id}",
            path_params={"patientId": patient_id, "resourceType": resource_type, "id": id},
            cast_to=_INGESTION,
        )

    async def delete_cda_r2_set(self, patient_id: str, set_id: str) -> Ingestion:
        """Delete every CDA R2 document of a set.

        Deletes every CDA R2 document with this `setId`. A document sent without a `setId` is a
        set of its own, named by its `ClinicalDocument/id`. The response is a receipt: the
        patient graph changes once the ingestion settles, so poll the ingestion to follow it.
        """
        return await self._http.request(
            "DELETE",
            "/v1/patients/{patientId}/ingestions/cda/r2/sets/{setId}",
            path_params={"patientId": patient_id, "setId": set_id},
            cast_to=_INGESTION,
        )

    async def delete_cda_r2(self, patient_id: str, document_id: str) -> Ingestion:
        """Delete a CDA R2 document.

        Deletes one CDA R2 document, identified by its `ClinicalDocument/id`. The response is a
        receipt: the patient graph changes once the ingestion settles, so poll the ingestion to
        follow it. Sending the document again afterwards creates it anew.
        """
        return await self._http.request(
            "DELETE",
            "/v1/patients/{patientId}/ingestions/cda/r2/clinical-documents/{documentId}",
            path_params={"patientId": patient_id, "documentId": document_id},
            cast_to=_INGESTION,
        )

    async def delete_file(self, patient_id: str, file_id: str) -> Ingestion:
        """Delete a file.

        Deletes one file, every version of it, identified by its `fileId`. The response is a
        receipt: the patient graph changes once the ingestion settles, so poll the ingestion to
        follow it. Sending a file under that `fileId` afterwards creates it anew.
        """
        return await self._http.request(
            "DELETE",
            "/v1/patients/{patientId}/ingestions/files/{fileId}",
            path_params={"patientId": patient_id, "fileId": file_id},
            cast_to=_INGESTION,
        )

    async def ingest_fhir_r4(
        self, patient_id: str, body: IngestFhirBody | dict[str, Any]
    ) -> Ingestion:
        """Ingest FHIR R4.

        Submits a FHIR R4 Bundle or a single resource. The response is a receipt: ingestion
        continues after it is returned, so poll the ingestion to follow it. The version is part
        of the path because a Bundle does not state which FHIR release it is written against.

        Each resource is a record named by its `resourceType` and `id`, which every resource
        must carry. Sending a resource again under the same `resourceType` and `id` replaces it
        and sending it unchanged changes nothing. A Bundle entry with `request.method` `DELETE`,
        a `request.url` such as `Condition/cond-42` and no resource deletes that resource; one
        naming a resource the patient does not have deletes nothing and is listed in `intake` as
        `ignored` with reason `not_found`.
        """
        return await self._http.request(
            "POST",
            "/v1/patients/{patientId}/ingestions/fhir/r4",
            path_params={"patientId": patient_id},
            json=body,
            cast_to=_INGESTION,
        )

    async def ingest_fhir_r5(
        self, patient_id: str, body: IngestFhirBody | dict[str, Any]
    ) -> Ingestion:
        """Ingest FHIR R5.

        Submits a FHIR R5 Bundle or a single resource. The response is a receipt: ingestion
        continues after it is returned, so poll the ingestion to follow it. The version is part
        of the path because a Bundle does not state which FHIR release it is written against.

        Each resource is a record named by its `resourceType` and `id`, which every resource
        must carry. Sending a resource again under the same `resourceType` and `id` replaces it
        and sending it unchanged changes nothing. A Bundle entry with `request.method` `DELETE`,
        a `request.url` such as `Condition/cond-42` and no resource deletes that resource; one
        naming a resource the patient does not have deletes nothing and is listed in `intake` as
        `ignored` with reason `not_found`.
        """
        return await self._http.request(
            "POST",
            "/v1/patients/{patientId}/ingestions/fhir/r5",
            path_params={"patientId": patient_id},
            json=body,
            cast_to=_INGESTION,
        )

    async def ingest_cda_r2(self, patient_id: str, content: str) -> Ingestion:
        """Ingest CDA R2.

        Submits CDA R2 documents as XML. Post one document as the request body with
        `Content-Type: application/cda+xml`, or several as `multipart/form-data` with one
        `documents` part per document.

        The response is a receipt: ingestion continues after it is returned, so poll the
        ingestion to follow it. `intake` comes back index-aligned with the documents you sent,
        so it stays clear which document held what — and if any document cannot be parsed the
        whole request is rejected and nothing is stored.

        Each document is a record named by its `ClinicalDocument/id`, which every document must
        carry. Sending a document again under the same `id` replaces it, and sending it
        unchanged changes nothing.
        """
        return await self._http.request(
            "POST",
            "/v1/patients/{patientId}/ingestions/cda/r2",
            path_params={"patientId": patient_id},
            content=content,
            content_type="application/cda+xml",
            cast_to=_INGESTION,
        )

    async def ingest_sessions(
        self, patient_id: str, body: IngestSessionsBody | dict[str, Any]
    ) -> Ingestion:
        """Ingest sessions.

        Submits one or more conversation transcripts. Each transcript is stored as a session —
        under the `sessionId` it declares, or a generated one — and the patient's memories are
        formed from it as ingestion proceeds.

        The response is a receipt: ingestion continues after it is returned, so poll the
        ingestion to follow it. `intake` comes back index-aligned with the sessions you sent,
        each item naming the session its transcript was stored under.

        Resending a session under the same `sessionId` is safe: messages already stored are
        recognised and not staged again, and turns added at the end are appended. A transcript
        without a `sessionId` always opens a new session. A transcript that edits, removes or
        reorders stored turns is refused. If any transcript is refused, the whole request is
        rejected and nothing is stored.
        """
        return await self._http.request(
            "POST",
            "/v1/patients/{patientId}/ingestions/sessions",
            path_params={"patientId": patient_id},
            json=body,
            cast_to=_INGESTION,
        )

    async def ingest_files(self, patient_id: str, body: dict[str, Any]) -> Ingestion:
        """Ingest files.

        Submits PDF, TIFF, JPEG or PNG files as `multipart/form-data`, one `files` part per
        file. Text is extracted page by page after the response is returned.

        A request holds at most 5 files and 64 MB in total; over either limit it is answered
        `413` and nothing is stored. A file over 64 MB or 50 pages is skipped and its `intake`
        entry is `ignored` with reason `over_limit`, while the other files are still ingested.

        Name each file with a `fileIds` field, one per file in the same order as `files`, such
        as the id of the document in your own system. Send a `fileIds` value for every file or
        for none; a file sent without one gets a generated id. Sending a file again under the
        same `fileId` with other content replaces it, and sending the same content changes
        nothing, whatever its filename.

        The response is a receipt: ingestion continues after it is returned, so poll the
        ingestion to follow it. `intake` comes back index-aligned with the files you sent, each
        item carrying its file's `fileId` and counting its pages once the file is read.
        """
        return await self._http.request(
            "POST",
            "/v1/patients/{patientId}/ingestions/files",
            path_params={"patientId": patient_id},
            multipart=body,
            cast_to=_INGESTION,
        )
