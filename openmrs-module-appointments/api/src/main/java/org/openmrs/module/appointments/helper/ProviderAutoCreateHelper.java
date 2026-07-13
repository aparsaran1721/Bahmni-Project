package org.openmrs.module.appointments.helper;

import org.apache.commons.logging.Log;
import org.apache.commons.logging.LogFactory;
import org.openmrs.Person;
import org.openmrs.Provider;
import org.openmrs.ProviderAttribute;
import org.openmrs.ProviderAttributeType;
import org.openmrs.User;
import org.openmrs.api.ProviderService;
import org.openmrs.api.UserService;
import org.openmrs.api.context.Context;

import java.util.Collection;
import java.util.HashSet;
import java.util.List;
import java.util.Set;

public class ProviderAutoCreateHelper {
    private static final Log log = LogFactory.getLog(ProviderAutoCreateHelper.class);
    private static long lastSyncTimeMillis = 0L;
    private static final long THROTTLE_INTERVAL_MS = 3000L; // 3 seconds throttle

    public static synchronized void syncUsersToProviders(boolean force) {
        long now = System.currentTimeMillis();
        if (!force && (now - lastSyncTimeMillis) < THROTTLE_INTERVAL_MS) {
            return;
        }
        try {
            UserService userService = Context.getUserService();
            ProviderService providerService = Context.getProviderService();
            if (userService == null || providerService == null) {
                return;
            }
            List<User> users = userService.getAllUsers();
            List<Provider> existingProviders = providerService.getAllProviders(true);
            Set<Integer> personIdsWithProvider = new HashSet<>();

            // 1. Ensure all existing providers have Available for appointments = true and practitioner_type = Doctor
            if (existingProviders != null) {
                for (Provider p : existingProviders) {
                    if (p.getPerson() != null && p.getPerson().getPersonId() != null) {
                        personIdsWithProvider.add(p.getPerson().getPersonId());
                    }
                    try {
                        ensureProviderAttributes(p, providerService);
                    } catch (Exception e) {
                        log.warn("Could not ensure attributes for provider " + p.getName(), e);
                    }
                }
            }

            // 2. Auto-create Providers for Users who don't have one
            if (users != null) {
                for (User user : users) {
                    if (user != null && !user.isRetired() && user.getPerson() != null) {
                        Person person = user.getPerson();
                        if (person.getPersonId() != null && !personIdsWithProvider.contains(person.getPersonId())) {
                            try {
                                Provider provider = new Provider();
                                provider.setPerson(person);
                                String identifier = user.getUsername();
                                if (identifier == null || identifier.trim().isEmpty()) {
                                    identifier = "PRV-" + person.getPersonId();
                                }
                                provider.setIdentifier(identifier);
                                String name = person.getPersonName() != null ? person.getPersonName().getFullName() : identifier;
                                provider.setName(name);
                                providerService.saveProvider(provider);
                                personIdsWithProvider.add(person.getPersonId());
                                ensureProviderAttributes(provider, providerService);
                                log.info("Auto-created OpenMRS Provider for User: " + identifier + " (Person ID: " + person.getPersonId() + ")");
                            } catch (Exception e) {
                                log.warn("Could not auto-create provider for user " + user.getUsername(), e);
                            }
                        }
                    }
                }
            }
            lastSyncTimeMillis = System.currentTimeMillis();
        } catch (Exception e) {
            log.warn("Error during ProviderAutoCreateHelper syncUsersToProviders", e);
        }
    }

    private static void ensureProviderAttributes(Provider provider, ProviderService providerService) {
        List<ProviderAttributeType> attrTypes = providerService.getAllProviderAttributeTypes();
        if (attrTypes == null || attrTypes.isEmpty()) {
            return;
        }
        boolean modified = false;
        for (ProviderAttributeType attrType : attrTypes) {
            String name = attrType.getName();
            if (name == null) continue;
            if (name.equalsIgnoreCase("Available for appointments") || name.equalsIgnoreCase("AvailableForAppointments")) {
                Collection<ProviderAttribute> existing = provider.getActiveAttributes(attrType);
                if (existing == null || existing.isEmpty()) {
                    ProviderAttribute attr = new ProviderAttribute();
                    attr.setAttributeType(attrType);
                    attr.setValue("true");
                    provider.addAttribute(attr);
                    modified = true;
                }
            } else if (name.equalsIgnoreCase("practitioner_type") || name.equalsIgnoreCase("practitionerType")) {
                Collection<ProviderAttribute> existing = provider.getActiveAttributes(attrType);
                if (existing == null || existing.isEmpty()) {
                    ProviderAttribute attr = new ProviderAttribute();
                    attr.setAttributeType(attrType);
                    attr.setValue("Doctor");
                    provider.addAttribute(attr);
                    modified = true;
                }
            }
        }
        if (modified) {
            providerService.saveProvider(provider);
        }
    }
}
