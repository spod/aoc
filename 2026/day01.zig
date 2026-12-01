const std = @import("std");

const Record = struct {
    const Self = @This();
    k: i32,
    v: i32,

    pub fn compare(_: Self, a: Self, b: Self) bool {
        return a.v < b.v;
    }
};

fn cmpByRecord(_: void, a: Record, b: Record) bool {
    return a.compare(a, b);
}

pub fn main() !void {
    var arena: std.heap.ArenaAllocator = .init(std.heap.page_allocator);
    defer arena.deinit();
    const allocator = arena.allocator();
    const input = @embedFile("inputs/day01");

    // first build a map of input: count
    var map: std.AutoHashMap(i32, i32) = .init(allocator);

    var lines = std.mem.splitAny(u8, input, "\n");
    while (lines.next()) |line| {
        const cid = try std.fmt.parseInt(i32, line, 10);
        if (map.contains(cid)) {
            const val = map.get(cid);
            if (val != null) {
                try map.put(cid, val.? + 1);
            }
        } else {
            try map.put(cid, 1);
        }
    }

    // convert map to an arraylist of Record
    var records: std.ArrayList(Record) = .empty;
    defer records.deinit(allocator);

    var item_iterator = map.iterator();
    while (item_iterator.next()) |entry| {
        try records.append(allocator, Record{ .k = entry.key_ptr.*, .v = entry.value_ptr.* });
    }

    const records_list = try records.toOwnedSlice(allocator);

    std.mem.sort(Record, records_list, {}, cmpByRecord);
    // std.debug.print("records: {any}\n", .{records_list});

    const pa_result = records_list[records_list.len - 1].k * records_list[records_list.len - 2].k * records_list[records_list.len - 3].k;
    std.debug.print("partA: {}\n", .{pa_result});

    const pb_result = records_list[0].k * records_list[1].k * records_list[2].k;
    std.debug.print("partB: {}\n", .{pb_result});
}
